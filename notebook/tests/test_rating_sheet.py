"""Test notebook/sections/08_human_eval.py: the choice of the conversations we rate, and the sheet.

No model is needed. 20 made-up dialogues are built from the pilot 3 file, with judge scores for which
we know which dialogues have to be chosen.

    python notebook/tests/test_rating_sheet.py          (from the top folder of the repo)
"""
import csv
import json
import os
import sys
import tempfile

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from load_sections import load  # noqa: E402

PILOT_FILE = os.path.join("results", "pilot", "pilot3_conversations.jsonl")
with open(PILOT_FILE, encoding="utf-8") as f:
    pilot = [json.loads(line) for line in f if line.strip()]

# 20 dialogues with the ids 1 to 20, each with Expert A and Expert B (the texts are copies of the pilot).
conversations = []
for dialogue_id in range(1, 21):
    for expert in ["A", "B"]:
        source = pilot[(2 * dialogue_id + (expert == "B")) % len(pilot)]
        conversations.append(dict(source, dialogue_id=dialogue_id, expert_version=expert))

# Judge scores: Expert A always gets 5, 5, 5, yes. Expert B is lower in dialogues 1 to 11:
# dialogue 1 differs in "fulfilled" only (counts 4), dialogues 2 to 11 differ by 12 down to 3 points.
# Dialogue 20 has a missing answer, so it must be left out.
judge_rows = []
for dialogue_id in range(1, 21):
    judge_rows.append({"dialogue_id": dialogue_id, "expert": "A", "appropriateness": 5, "aspect_accuracy": 5,
                       "sentiment_accuracy": 5, "fulfilled": 1})
    low = {2: (1, 1, 1), 3: (1, 1, 2), 4: (1, 1, 3), 5: (1, 1, 4), 6: (1, 1, 5), 7: (1, 2, 5), 8: (1, 3, 5),
           9: (1, 4, 5), 10: (2, 4, 5), 11: (3, 4, 5)}.get(dialogue_id, (5, 5, 5))
    judge_rows.append({"dialogue_id": dialogue_id, "expert": "B", "appropriateness": low[0], "aspect_accuracy": low[1],
                       "sentiment_accuracy": low[2], "fulfilled": 0 if dialogue_id == 1 else 1})
judge_scores = pd.DataFrame(judge_rows)
judge_scores.loc[(judge_scores["dialogue_id"] == 20) & (judge_scores["expert"] == "B"), "aspect_accuracy"] = None

criteria = {"appropriateness": "", "aspect_accuracy": "", "sentiment_accuracy": "", "fulfilled": ""}
results_dir = tempfile.mkdtemp()


def run_section(scores):
    start = load(["03_data.py"], {"SEED": 3407})        # the real data section, for format_history
    start.update({"pd": pd, "RESULTS_DIR": results_dir, "conversations": conversations, "judge_scores": scores,
                  "JUDGE_CRITERIA": criteria, "YES_NO_CRITERIA": ["fulfilled"]})
    return load(["08_human_eval.py"], start)


nb = run_section(judge_scores)

# ---- the choice ----
# differences: dialogue 2 has 12, then 11, 10, 9, 8, 7, 6, 5 (dialogue 9), then 4 for dialogue 1 and 4 for dialogue 10
assert nb["most_different"] == [2, 3, 4, 5, 6, 7, 8, 9, 1, 10], nb["most_different"]
assert len(nb["at_random"]) == 5 and not set(nb["at_random"]) & set(nb["most_different"])
assert 20 not in nb["RATED_DIALOGUES"]                  # the judge did not answer everything there
assert len(nb["judged"]) == 19

# ---- the sheet and the key ----
with open(nb["SHEET_PATH"], encoding="utf-8", newline="") as f:
    sheet = list(csv.DictReader(f))
key = pd.read_csv(nb["KEY_PATH"])
assert len(sheet) == 30 and len(key) == 30
assert "expert" not in sheet[0] and "dialogue_id" not in sheet[0]      # the sheet does not say which Expert it was
assert all(row[name] == "" for row in sheet for name in criteria)      # nothing is filled in
assert sorted(key["dialogue_id"]) == sorted(nb["RATED_DIALOGUES"] * 2)
assert all(sorted(group["expert"]) == ["A", "B"] for _, group in key.groupby("dialogue_id"))    # both conversations of a dialogue
assert list(key["expert"]) != sorted(key["expert"]) and list(key["dialogue_id"]) != sorted(key["dialogue_id"])   # shuffled
record_of = {(r["dialogue_id"], r["expert_version"]): r for r in conversations}
for row, (_, k) in zip(sheet, key.iterrows()):
    record = record_of[(k["dialogue_id"], k["expert"])]
    assert int(row["item"]) == k["item"] and row["reply"] == record["final_reply"]
    assert record["history"][-1]["text"] in row["dialogue"] and record["gold_reviews"][0] in row["review_sentences"]

# ---- a second run gives the same choice and does not write the sheet again ----
written = os.path.getmtime(nb["SHEET_PATH"])
nb = run_section(judge_scores)
assert os.path.getmtime(nb["SHEET_PATH"]) == written

# ---- if the judge scores change so that the choice changes, the run stops and the sheet is kept ----
changed = judge_scores.copy()
changed.loc[(changed["dialogue_id"] == 15) & (changed["expert"] == "B"), ["appropriateness", "aspect_accuracy"]] = 1
try:
    run_section(changed)
    raise SystemExit("NOT STOPPED: another choice was accepted next to a saved key")
except AssertionError as error:
    assert "saved key" in str(error)
assert os.path.getmtime(nb["SHEET_PATH"]) == written

print("OK: 10 dialogues by difference in the expected order, 5 at random, 30 rows in the sheet without the Expert,")
print("    the key leads back to the conversations, and a changed choice stops next to a saved key")
