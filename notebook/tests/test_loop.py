"""Test the conversation loop of notebook/sections/04_methodology.py without the language model.

Canned replies stand in for the model. We check that every way a conversation can go
ends the way the design says, and that the Beginner never gets to see a review.

    python notebook/tests/test_loop.py          (from the top folder of the repo)
"""
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ["CAI_WORK_DIR"] = tempfile.mkdtemp()
from load_sections import load  # noqa: E402

nb = load(["02_setup.py", "03_data.py", "04_methodology.py"])
calls = []          # every prompt the fake model got: (agent, messages)
behaviour = "quick"


def fake_generate(messages, max_new_tokens):
    """Canned replies. What the Beginner does is set by `behaviour`."""
    system, last = messages[0]["content"], messages[-1]["content"]
    own_messages = sum(m["role"] == "assistant" for m in messages)     # for the Beginner this counts message 1 too
    is_beginner = system.startswith("You are the Beginner")
    calls.append(("beginner" if is_beginner else "expert", [dict(m) for m in messages]))
    forced = "This is your last message" in last
    if not is_beginner:
        text = "Most reviewers say the wifi is fast, one says it is slow."
        if behaviour == "expert_answers":
            text += " <answer>The wifi is fast.</answer>"       # not the Expert's job: has to be cut out
    elif behaviour == "never" or (behaviour == "followup" and own_messages == 1):
        text = "I am not sure." if forced else "Is it also free?"
    else:
        text = "<answer>Most guests say the wifi is fast, one found it slow.</answer>"
    return text, len(text.split()), sum(len(m["content"].split()) for m in messages)


nb["generate"] = fake_generate

# (number of messages, how it stopped) for each behaviour
EXPECTED = {
    "quick": (3, "answer_tag"),            # quote and ask, answer, reply
    "followup": (5, "answer_tag"),         # one follow-up question in between
    "never": (7, "cap"),                   # the Beginner never writes the tag
    "expert_answers": (3, "answer_tag"),   # an answer from the Expert does not count
}

dialogue_ids = nb["DIALOGUE_IDS"][:4]
checked = 0
first_messages = {}     # dialogue id -> the different first messages seen for it
for dialogue_id in dialogue_ids:
    label, history = nb["labels"][dialogue_id], nb["logs"][dialogue_id]
    place = label["knowledge"][0]
    entity_name, reviews = nb["review_sentences"](place["domain"], place["entity_id"])
    all_sentences = [s for review in reviews for s in review]
    for expert_version in nb["EXPERT_CONFIG"]:
        for behaviour in EXPECTED:
            calls.clear()
            record = nb["run_conversation"](history, entity_name, reviews, expert_version)
            case = (dialogue_id, expert_version, behaviour)
            agents = [m["agent"] for m in record["messages"]]

            # the Beginner starts, the agents take turns, the Beginner has the last word
            assert agents[0] == "beginner" and agents[-1] == "beginner", case
            assert all(a != b for a, b in zip(agents, agents[1:])), case
            assert (record["n_messages"], record["stop_reason"]) == EXPECTED[behaviour], (case, record["n_messages"])
            # message 1 is written by code: it quotes every turn of the dialogue word for word and costs no tokens
            assert all(turn["text"] in record["messages"][0]["text"] for turn in history), case
            assert record["messages"][0]["new_tokens"] == 0, case
            # the Expert gets message 1, and both Experts get the same one
            first_expert_prompt = next(messages for agent, messages in calls if agent == "expert")
            assert record["messages"][0]["text"] in first_expert_prompt[1]["content"], case
            first_messages.setdefault(dialogue_id, set()).add(record["messages"][0]["text"])
            # there is always a reply, and it has no tags in it
            assert record["final_reply"] and "<answer>" not in record["final_reply"], case

            # answers that do not count are cut out and marked
            if behaviour == "expert_answers":
                assert record["messages"][1]["format_ok"] is False and "<answer>" not in record["messages"][1]["text"], case
            if behaviour == "never":
                assert record["messages"][-1]["format_ok"] is False, case      # no tag even when told to finish
                assert "This is your last message" in calls[-1][1][-1]["content"], case

            # the Beginner never sees a review: no review sentence is in any prompt it gets
            for agent, messages in calls:
                prompt = "\n".join(m["content"] for m in messages)
                if agent == "beginner":
                    assert not any(s in prompt for s in all_sentences if len(s) > 25), case
            # Expert A has all review sentences in its prompt, Expert B only the closest ones
            expert_system = next(messages for agent, messages in calls if agent == "expert")[0]["content"]
            in_prompt = sum(s in expert_system for s in all_sentences)
            if expert_version == "A":
                assert in_prompt == len(all_sentences) and record["retrieved_sentences"] is None, case
            else:
                assert len(record["retrieved_sentences"]) == nb["TOP_K_SENTENCES"], case
                assert all(s in expert_system for s in record["retrieved_sentences"]), case
                assert in_prompt < len(all_sentences), case
            checked += 1

assert all(len(texts) == 1 for texts in first_messages.values())     # one first message per dialogue, whatever the Expert

# 05_run.py with the fake model: it saves one line per conversation, each with its own seed,
# and a second start runs nothing again.
behaviour = "quick"
nb["DIALOGUE_IDS"] = dialogue_ids[:2]
load(["05_run.py"], nb)
assert len(nb["conversations"]) == 4
assert all(r["config"]["conversation_seed"] == nb["SEED"] + r["dialogue_id"] for r in nb["conversations"])
calls_before = len(calls)
nb["run_all_conversations"](nb["DIALOGUE_IDS"], nb["CONVERSATIONS_PATH"])
assert len(calls) == calls_before and len(nb["load_conversations"](nb["CONVERSATIONS_PATH"])) == 4

print(f"OK: {checked} conversations checked ({len(dialogue_ids)} dialogues x {len(nb['EXPERT_CONFIG'])} Experts x {len(EXPECTED)} behaviours)")
