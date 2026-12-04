# %% [markdown]
# # Pilot 2: fixed prompts, and three candidates for Expert B
#
# The first pilot (results/pilot/pilot1-findings.md) showed three problems:
#
# 1. The agents did not know who they were talking to. They wrote "the Expert has confirmed..."
#    to the Expert itself, and the same wording ended up in the reply for the user.
# 2. The Beginner sometimes passed on an earlier user turn and not the last one.
# 3. Expert B did not keep to its step format (steps inside the output tag, no tag, or no steps).
#
# This pilot tests fixes for 1 and 2, and three ways to build Expert B that do not depend
# on a small model keeping to a format:
#
# - `B_steps`: two model calls. First list the review sentences about the topic, then answer from that list.
# - `B_retrieval`: the Expert's prompt holds only the review sentences closest to the question (Lecture 9).
# - `B_thinking`: same prompt as Expert A, but with Qwen3's thinking mode switched on.
#
# The Beginner writes the final reply in all of them (see the findings file for why).
# This is a test script, not the final notebook.

# %%
import json
import os
import random
import re
import subprocess
import time

N_DIALOGUES = 6
MODEL_NAME = "Qwen/Qwen3-1.7B"
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"   # small sentence encoder for B_retrieval
SEED = 3407
# Sampling values from the Qwen3 model card, one set per mode.
SAMPLING = {False: {"temperature": 0.7, "top_p": 0.8, "top_k": 20},     # thinking off
            True: {"temperature": 0.6, "top_p": 0.95, "top_k": 20}}     # thinking on
MAX_MESSAGES = 7                    # the Beginner speaks on odd messages, so message 7 is the Beginner's
FIRST_MESSAGE_THAT_MAY_FINISH = 3   # the Expert has to answer once before the Beginner may finish
TOP_K_SENTENCES = 8                 # for B_retrieval (our setting)
THINK_END_TOKEN = 151668            # id of </think> in the Qwen3 tokenizer (from the model card)

# Which Expert versions to run, and optionally which dialogues. Set from outside for short test runs.
VARIANTS = os.environ.get("PILOT_VARIANTS", "A,B_steps,B_retrieval,B_thinking").split(",")
ONLY_DIALOGUES = [int(x) for x in os.environ.get("PILOT_DIALOGUES", "").split(",") if x]

# %%
ON_KAGGLE = os.path.exists("/kaggle/working")
WORK_DIR = "/kaggle/working" if ON_KAGGLE else os.environ.get("PILOT_WORK_DIR", os.getcwd())
DATA_DIR = os.environ.get("PILOT_DATA_DIR", os.path.join(WORK_DIR, "dstc11-track5", "data"))
OUT_NAME = os.environ.get("PILOT_OUT", "pilot2_conversations.jsonl")

if not os.path.exists(DATA_DIR):
    subprocess.run(["git", "clone", "--depth", "1", "https://github.com/lkra/dstc11-track5.git",
                    os.path.join(WORK_DIR, "dstc11-track5")], check=True)

with open(os.path.join(DATA_DIR, "test", "logs.json")) as f:
    logs = json.load(f)
with open(os.path.join(DATA_DIR, "test", "labels.json")) as f:
    labels = json.load(f)
with open(os.path.join(DATA_DIR, "knowledge.json")) as f:
    knowledge_base = json.load(f)


# %%
def is_usable(label):
    """A dialogue is usable if it has a reference answer, its knowledge is reviews only,
    and it is about one hotel or restaurant."""
    if not label.get("target"):
        return False
    knowledge = label["knowledge"]
    if any(k.get("doc_type", "review") != "review" for k in knowledge):
        return False
    return len({(k["domain"], str(k["entity_id"])) for k in knowledge}) == 1


def pick_dialogues(n, seed):
    """Draw n usable dialogues at random, half hotel and half restaurant. Same draw as pilot 1."""
    rng = random.Random(seed)
    by_domain = {"hotel": [], "restaurant": []}
    for i, label in enumerate(labels):
        if is_usable(label):
            domain = label["knowledge"][0]["domain"]
            if domain in by_domain:
                by_domain[domain].append(i)
    n_restaurant = n // 2
    return sorted(rng.sample(by_domain["hotel"], n - n_restaurant) + rng.sample(by_domain["restaurant"], n_restaurant))


def review_sentences(domain, entity_id):
    """The name of the place and its reviews as a list of reviews, each a list of sentences."""
    place = knowledge_base[domain][str(entity_id)]
    return place["name"], [list(review["sentences"].values()) for review in place["reviews"].values()]


def gold_review_sentences(label):
    """The review sentences the dataset marks as relevant. The agents never see these."""
    return [knowledge_base[k["domain"]][str(k["entity_id"])]["reviews"][str(k["doc_id"])]["sentences"][str(k["sent_id"])]
            for k in label["knowledge"]]


def format_history(history):
    """The dialogue with the user as text. The service's turns are called "Service", so that
    the Beginner does not mix them up with the Expert (it did in pilot 1, where they were "Assistant")."""
    return "\n".join(("User: " if turn["speaker"] == "U" else "Service: ") + turn["text"] for turn in history)


# %% [markdown]
# ## The prompts
# What changed against pilot 1:
# - Each agent is told who reads its messages and who writes the ones it gets.
# - The user's last message is repeated on its own line, because the dialogues are long (up to 17 turns).
# - The reply for the user has to speak to the user and must not mention the Expert or review numbers.
# - Messages from the other agent arrive with its name in front ("Expert: ...").

# %%
BEGINNER_PROMPT = """You are the Beginner, a new assistant at a booking service for hotels and restaurants.
A user asked something that you cannot answer, because you have not read the customer reviews.
You are now chatting with the Expert, a colleague who has read the reviews.
Every message you write is read by the Expert. Every message you get is written by the Expert. The user does not see this chat.
Never invent facts about the place.

How to work:
1. In your first message, tell the Expert in one sentence what the user asks in their last message, and ask what the reviews say about it. Do not answer the user yet.
2. Read the Expert's answer. If it does not cover the user's last message, ask the Expert one short follow-up question.
3. When the Expert's answer covers it, write the reply for the user between <answer> and </answer>. In the reply, speak to the user as "you". Use only what the Expert told you. Do not mention the Expert, this chat or review numbers. One to three sentences."""

EXPERT_PROMPT = """You are the Expert, an experienced assistant at a booking service. You have read the customer reviews of {name}.
The Beginner, a new colleague, chats with you because a user asked something about {name}.
Every message you get is written by the Beginner. Every message you write is read by the Beginner. The user does not see this chat.

{knowledge_title}
{knowledge}

{task}"""

EXPERT_TASK = ("Answer the Beginner's question about the user's last message, using only these reviews. "
               "Say what the reviewers think about the thing the user asks about, and leave other topics out. "
               "If their opinions differ, say so. If the reviews do not mention it, say that. "
               "Do not give review numbers. Two or three sentences.")

# Only for B_steps: the first of its two model calls.
EVIDENCE_TASK = ("Do not answer yet. First copy the review sentences that are about the thing the user asks about "
                 "in their last message. One sentence per line, at most 8. After each sentence write (positive) or (negative). "
                 "If no sentence is about it, write NONE.")
ANSWER_FROM_EVIDENCE = ("Now answer the Beginner, using only the sentences you listed. Say what the reviewers think, "
                        "and say so if their opinions differ. If you listed NONE, say the reviews do not mention it. "
                        "Do not give review numbers. Two or three sentences.")

# Everything that differs between the Expert versions is in this table.
#   knowledge:     "all" = all reviews of the place in the prompt, "retrieved" = only the closest sentences
#   evidence_step: one extra model call that lists the relevant sentences before the answer
#   thinking:      Qwen3 thinking mode
EXPERT_CONFIG = {
    "A":           {"knowledge": "all",       "evidence_step": False, "thinking": False, "max_new_tokens": 300},
    "B_steps":     {"knowledge": "all",       "evidence_step": True,  "thinking": False, "max_new_tokens": 300},
    "B_retrieval": {"knowledge": "retrieved", "evidence_step": False, "thinking": False, "max_new_tokens": 300},
    "B_thinking":  {"knowledge": "all",       "evidence_step": False, "thinking": True,  "max_new_tokens": 1500},
}
BEGINNER_MAX_NEW_TOKENS = 300

# %%
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

torch.manual_seed(SEED)
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
if torch.cuda.is_available():
    model = AutoModelForCausalLM.from_pretrained(MODEL_NAME, torch_dtype="auto", device_map="auto")
else:
    model = AutoModelForCausalLM.from_pretrained(MODEL_NAME, torch_dtype=torch.float32)   # slow, only for testing


def generate(messages, max_new_tokens, thinking=False):
    """One model call. Returns the answer, the thinking text (empty if thinking is off),
    the number of new tokens and the number of prompt tokens."""
    text = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True, enable_thinking=thinking)
    inputs = tokenizer([text], return_tensors="pt").to(model.device)
    with torch.no_grad():
        output = model.generate(**inputs, max_new_tokens=max_new_tokens, do_sample=True, **SAMPLING[thinking])
    new_ids = output[0][inputs.input_ids.shape[1]:].tolist()
    # In thinking mode the model first writes its reasoning and closes it with </think>.
    cut = len(new_ids) - new_ids[::-1].index(THINK_END_TOKEN) if THINK_END_TOKEN in new_ids else 0
    thought = tokenizer.decode(new_ids[:cut], skip_special_tokens=True).replace("<think>", "").replace("</think>", "").strip()
    answer = tokenizer.decode(new_ids[cut:], skip_special_tokens=True).strip()
    return answer, thought, len(new_ids), inputs.input_ids.shape[1]


# %% [markdown]
# ## Retrieval for B_retrieval
# Every review sentence of the place and the question are turned into vectors with a small sentence
# encoder. The Expert gets the sentences with the highest cosine similarity to the question.

# %%
_encoder = None


def closest_sentences(query, reviews, k):
    """The k review sentences closest to the query, in their original order."""
    global _encoder
    if _encoder is None:
        from sentence_transformers import SentenceTransformer
        _encoder = SentenceTransformer(EMBEDDING_MODEL)
    sentences = [s for review in reviews for s in review]
    vectors = _encoder.encode([query] + sentences, normalize_embeddings=True)
    scores = vectors[1:] @ vectors[0]                 # cosine similarity, the vectors have length 1
    best = sorted(sorted(range(len(sentences)), key=lambda i: -scores[i])[:k])
    return [sentences[i] for i in best]


# %% [markdown]
# ## The agents and one conversation

# %%
ANSWER_TAG = re.compile(r"<answer>(.*?)</answer>", re.DOTALL)


class Agent:
    """An agent keeps its own view of the chat: what it wrote is "assistant", what it gets is "user"."""

    def __init__(self, name, system_prompt, max_new_tokens, thinking=False, evidence_step=False):
        self.name = name
        self.max_new_tokens = max_new_tokens
        self.thinking = thinking
        self.evidence_step = evidence_step
        self.view = [{"role": "system", "content": system_prompt}]

    def hear(self, text):
        self.view.append({"role": "user", "content": text})

    def speak(self):
        """Write the next message. Returns the message, the hidden work behind it, new tokens, prompt tokens, seconds."""
        start = time.time()
        hidden, new_tokens = "", 0
        if self.evidence_step:
            # B_steps, call 1: list the relevant sentences. The Beginner does not get this list.
            incoming = self.view[-1]["content"]
            self.view[-1]["content"] = incoming + "\n\n" + EVIDENCE_TASK
            hidden, _, n, _ = generate(self.view, self.max_new_tokens)
            new_tokens += n
            self.view[-1]["content"] = incoming
            self.view.append({"role": "assistant", "content": hidden})
            self.view.append({"role": "user", "content": ANSWER_FROM_EVIDENCE})
        text, thought, n, prompt_tokens = generate(self.view, self.max_new_tokens, self.thinking)
        new_tokens += n
        self.view.append({"role": "assistant", "content": text})
        return text, hidden or thought, new_tokens, prompt_tokens, round(time.time() - start, 2)


def run_conversation(history, entity_name, reviews, expert_version):
    config = EXPERT_CONFIG[expert_version]
    quoted = format_history(history)
    last_user_message = history[-1]["text"]

    if config["knowledge"] == "retrieved":
        title = f"The review sentences of {entity_name} that are closest to the user's last message:"
        knowledge = "\n".join("- " + s for s in closest_sentences(last_user_message, reviews, TOP_K_SENTENCES))
    else:
        title = f"Customer reviews of {entity_name}:"
        knowledge = "\n".join(f"Review {n}: " + " ".join(review) for n, review in enumerate(reviews, 1))

    beginner = Agent("beginner", BEGINNER_PROMPT, BEGINNER_MAX_NEW_TOKENS)
    expert = Agent("expert",
                   EXPERT_PROMPT.format(name=entity_name, knowledge_title=title, knowledge=knowledge, task=EXPERT_TASK),
                   config["max_new_tokens"], config["thinking"], config["evidence_step"])
    beginner.hear(f"Dialogue between the user and our booking service so far:\n{quoted}\n\n"
                  f"The user's last message, which needs a reply: \"{last_user_message}\"\n\n"
                  "Write your first message to the Expert.")

    messages, final_reply, stop_reason, expert_prompt_tokens = [], "", None, 0
    while stop_reason is None:
        n = len(messages) + 1
        speaker, listener = (beginner, expert) if n % 2 == 1 else (expert, beginner)
        is_last_allowed = n == MAX_MESSAGES
        if is_last_allowed:
            speaker.view[-1]["content"] += ("\n\nThis is your last message. Write the reply for the user now, "
                                            "between <answer> and </answer>.")
        text, hidden, new_tokens, prompt_tokens, seconds = speaker.speak()
        if speaker.name == "expert":
            expert_prompt_tokens = max(expert_prompt_tokens, prompt_tokens)

        answer = ANSWER_TAG.search(text)
        may_finish = speaker.name == "beginner" and n >= FIRST_MESSAGE_THAT_MAY_FINISH
        format_ok, visible = True, text
        if answer and not may_finish:
            # too early, or from the Expert: the answer does not count and is cut out
            visible, format_ok = ANSWER_TAG.sub("", text).strip(), False
        if n == 1:
            # Code puts the dialogue into message 1 word for word, so the quote is exact.
            visible = (f"Here is my dialogue with the user:\n{quoted}\n\n"
                       f"The user's last message: \"{last_user_message}\"\n\n" + (visible or "What do the reviews say about this?"))

        messages.append({"n": n, "agent": speaker.name, "text": visible, "hidden": hidden,
                         "new_tokens": new_tokens, "seconds": seconds, "format_ok": format_ok})

        if answer and may_finish:
            final_reply, stop_reason = answer.group(1).strip(), ("cap" if is_last_allowed else "answer_tag")
        elif is_last_allowed:
            # still no tag in the last message: the whole message is taken as the reply
            final_reply = text.replace("<answer>", "").replace("</answer>", "").strip()
            messages[-1]["format_ok"], stop_reason = False, "cap"
        else:
            listener.hear(f"{speaker.name.capitalize()}: {visible}")

    return {"expert_version": expert_version, "final_writer": "beginner",
            "config": dict(config, model=MODEL_NAME, seed=SEED, max_messages=MAX_MESSAGES,
                           sampling=SAMPLING[config["thinking"]], top_k_sentences=TOP_K_SENTENCES),
            "messages": messages, "final_reply": final_reply, "stop_reason": stop_reason,
            "n_messages": len(messages), "n_new_tokens": sum(m["new_tokens"] for m in messages),
            "seconds": round(sum(m["seconds"] for m in messages), 2), "expert_prompt_tokens": expert_prompt_tokens}


# %%
def print_conversation(record):
    print("=" * 100)
    print(f"dialogue {record['dialogue_id']} | {record['domain']} | {record['entity_name']} | Expert {record['expert_version']}")
    print("USER ASKED:", record["history"][-1]["text"])
    for m in record["messages"]:
        flag = "" if m["format_ok"] else "   [FORMAT PROBLEM]"
        print(f"\n--- message {m['n']}, {m['agent']}, {m['new_tokens']} tokens, {m['seconds']} s{flag}")
        # message 1 starts with the quoted dialogue, which is not printed again
        print(m["text"].split("\"\n\n", 1)[-1] if m["n"] == 1 else m["text"])
        if m["hidden"]:
            print("   (hidden) " + m["hidden"].replace("\n", "\n   "))
    print(f"\nFINAL REPLY ({record['stop_reason']}):", record["final_reply"])
    print("REFERENCE ANSWER:", record["reference_response"])
    print("RELEVANT REVIEW SENTENCES:", record["gold_reviews"], flush=True)


out_path = os.path.join(WORK_DIR, OUT_NAME)
records = []
for dialogue_id in (ONLY_DIALOGUES or pick_dialogues(N_DIALOGUES, SEED)):
    label, history = labels[dialogue_id], logs[dialogue_id]
    place = label["knowledge"][0]
    entity_name, reviews = review_sentences(place["domain"], place["entity_id"])
    for expert_version in VARIANTS:
        record = run_conversation(history, entity_name, reviews, expert_version)
        record.update({"dialogue_id": dialogue_id, "domain": place["domain"], "entity_id": str(place["entity_id"]),
                       "entity_name": entity_name, "history": history,
                       "gold_reviews": gold_review_sentences(label), "reference_response": label["response"]})
        records.append(record)
        print_conversation(record)
        with open(out_path, "a") as f:          # written after every conversation, so a stopped run keeps its results
            f.write(json.dumps(record) + "\n")

# %%
print(f"\n{'Expert':13}{'convs':>6}{'messages':>10}{'new tokens':>12}{'seconds':>9}{'by tag':>8}{'by cap':>8}"
      f"{'format problems':>17}{'Expert prompt tokens':>22}")
for expert_version in VARIANTS:
    rows = [r for r in records if r["expert_version"] == expert_version]
    n = len(rows)
    print(f"{expert_version:13}{n:>6}{sum(r['n_messages'] for r in rows) / n:>10.1f}"
          f"{sum(r['n_new_tokens'] for r in rows) / n:>12.0f}{sum(r['seconds'] for r in rows) / n:>9.1f}"
          f"{sum(r['stop_reason'] == 'answer_tag' for r in rows):>8}{sum(r['stop_reason'] == 'cap' for r in rows):>8}"
          f"{sum(not m['format_ok'] for r in rows for m in r['messages']):>17}"
          f"{sum(r['expert_prompt_tokens'] for r in rows) / n:>22.0f}")
print("\nsaved:", out_path)
