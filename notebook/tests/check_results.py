"""Check the file of the full run before anything is built on it.

The metrics, the judge and our ratings all read results/conversations.jsonl. A broken or
half file would only show much later. This script reads the file, checks it against the
fixed list of dialogues and prints a short summary. It needs no model and no data folder.

    python notebook/tests/check_results.py                                  (results/conversations.jsonl)
    python notebook/tests/check_results.py results/pilot/pilot3_conversations.jsonl 508,1143,1406,2122,2543,3502

Run it from the top folder of the repo. It ends with an error if the file cannot be used.
"""
import json
import statistics
import sys

path = sys.argv[1] if len(sys.argv) > 1 else "results/conversations.jsonl"
if len(sys.argv) > 2:
    expected_ids = [int(x) for x in sys.argv[2].split(",")]
else:
    with open("results/dialogue_ids.json", encoding="utf-8") as f:
        expected_ids = json.load(f)["dialogue_ids"]

FIELDS = ["dialogue_id", "domain", "entity_id", "entity_name", "expert_version", "config", "history",
          "gold_reviews", "reference_response", "messages", "retrieved_sentences", "final_reply",
          "stop_reason", "n_messages", "n_new_tokens", "seconds", "expert_prompt_tokens"]

errors = []      # the file cannot be used like this
to_know = []     # allowed, but worth a look before the results are written up

records = []
with open(path, encoding="utf-8") as f:
    for number, line in enumerate(f, 1):
        if not line.strip():
            continue
        try:
            records.append(json.loads(line))
        except json.JSONDecodeError:
            errors.append(f"line {number} is not complete JSON (was the run or the download cut off?)")

by_key = {}
for r in records:
    missing = [field for field in FIELDS if field not in r]
    if missing:
        errors.append(f"dialogue {r.get('dialogue_id')}, Expert {r.get('expert_version')}: fields missing: {missing}")
        continue
    key = (r["dialogue_id"], r["expert_version"])
    if key in by_key:
        errors.append(f"dialogue {key[0]}, Expert {key[1]} is in the file twice")
    by_key[key] = r

# 1. The dialogues are the ones of the fixed list, each with Expert A and Expert B.
found_ids = sorted({dialogue_id for dialogue_id, _ in by_key})
if found_ids != sorted(expected_ids):
    errors.append(f"not the expected dialogues. Missing: {sorted(set(expected_ids) - set(found_ids))}. "
                  f"Not in the list: {sorted(set(found_ids) - set(expected_ids))}")
for dialogue_id in found_ids:
    versions = sorted(v for d, v in by_key if d == dialogue_id)
    if versions != ["A", "B"]:
        errors.append(f"dialogue {dialogue_id} has Experts {versions}, not A and B")

# 2. Each conversation on its own.
for (dialogue_id, version), r in sorted(by_key.items()):
    name = f"dialogue {dialogue_id}, Expert {version}"
    messages, config = r["messages"], r["config"]
    if r["n_messages"] != len(messages) or r["n_new_tokens"] != sum(m["new_tokens"] for m in messages):
        errors.append(f"{name}: the counts do not fit the messages")
    if [m["agent"] for m in messages] != ["beginner", "expert"] * (len(messages) // 2) + ["beginner"]:
        errors.append(f"{name}: the agents do not take turns, or the Beginner does not write the last message")
    if messages[0]["new_tokens"] != 0:
        errors.append(f"{name}: message 1 should be fixed text with 0 new tokens")
    if r["stop_reason"] not in ("answer_tag", "cap"):
        errors.append(f"{name}: unknown stop reason {r['stop_reason']!r}")
    if len(messages) > config["max_messages"]:
        errors.append(f"{name}: more messages than the cap")
    if config.get("conversation_seed") != config["seed"] + dialogue_id:
        errors.append(f"{name}: the seed of the conversation is not seed + dialogue id")
    if version == "A" and r["retrieved_sentences"] is not None:
        errors.append(f"{name}: Expert A should have no retrieved sentences")
    if version == "B" and (r["retrieved_sentences"] is None or len(r["retrieved_sentences"]) != config["top_k_sentences"]):
        errors.append(f"{name}: Expert B should have {config['top_k_sentences']} retrieved sentences")
    if not r["gold_reviews"] or not r["reference_response"]:
        errors.append(f"{name}: the relevant review sentences or the reference answer are missing")
    if not r["final_reply"].strip():
        to_know.append(f"{name}: the final reply is empty")
    if "<answer>" in r["final_reply"] or "</answer>" in r["final_reply"]:
        to_know.append(f"{name}: the final reply still holds a tag")

# 3. Both Experts of a dialogue got the same first message and the same seed. Only then is the pair a fair comparison.
for dialogue_id in found_ids:
    a, b = by_key.get((dialogue_id, "A")), by_key.get((dialogue_id, "B"))
    if a and b:
        if a["messages"][0]["text"] != b["messages"][0]["text"]:
            errors.append(f"dialogue {dialogue_id}: Expert A and Expert B got a different message 1")
        same = ["model", "seed", "conversation_seed", "temperature", "top_p", "top_k", "max_messages"]
        if [a["config"].get(k) for k in same] != [b["config"].get(k) for k in same]:
            errors.append(f"dialogue {dialogue_id}: the settings of Expert A and Expert B differ")

# ---- the summary ----
print(path)
print(len(records), "conversations about", len(found_ids), "dialogues. Expected:", 2 * len(expected_ids), "about", len(expected_ids))
for version in ("A", "B"):
    rows = [r for (_, v), r in by_key.items() if v == version]
    if not rows:
        continue
    n_messages = [r["n_messages"] for r in rows]
    print(f"Expert {version}: {len(rows)} conversations"
          f" | messages: mean {statistics.mean(n_messages):.2f}, longest {max(n_messages)}"
          f" | with a follow-up question: {sum(n > 3 for n in n_messages)}"
          f" | stopped by the cap: {sum(r['stop_reason'] == 'cap' for r in rows)}"
          f" | messages with a format problem: {sum(not m['format_ok'] for r in rows for m in r['messages'])}"
          f" | new tokens: mean {statistics.mean(r['n_new_tokens'] for r in rows):.0f}"
          f" | Expert prompt tokens: mean {statistics.mean(r['expert_prompt_tokens'] for r in rows):.0f}"
          f" | seconds: mean {statistics.mean(r['seconds'] for r in rows):.1f}")
longest = max((m["new_tokens"] for r in by_key.values() for m in r["messages"]), default=0)
limit = max((max(r["config"]["beginner_max_new_tokens"], r["config"]["expert_max_new_tokens"]) for r in by_key.values()), default=0)
print("longest message:", longest, "tokens. The limit is", limit)
if longest >= limit:
    to_know.append("a message is as long as the token limit, so it was probably cut off")

for line in to_know:
    print("TO KNOW:", line)
for line in errors:
    print("ERROR:", line)
if errors:
    sys.exit(f"{len(errors)} errors: do not use this file yet")
print("OK: the file can be used")
