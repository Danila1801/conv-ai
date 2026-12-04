"""Test notebook/sections/07_judge.py without the judge model.

Canned answers stand in for the model. We check what the judge gets to see, how its answer is read,
the second try, the saved file, and that a saved answer is not asked again.

    python notebook/tests/test_judge.py          (from the top folder of the repo)
"""
import json
import os
import re
import sys
import tempfile

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from load_sections import SECTIONS, load  # noqa: E402

PILOT_FILE = os.path.join("results", "pilot", "pilot3_conversations.jsonl")
with open(PILOT_FILE, encoding="utf-8") as f:
    conversations = [json.loads(line) for line in f if line.strip()]

# What the sections before 07 give. 03_data.py is the real one, for format_history.
nb = load(["03_data.py"], {"SEED": 3407})
nb.update({"re": re, "pd": pd, "RESULTS_DIR": tempfile.mkdtemp(), "USE_SAVED_RESULTS": False,
           "conversations": conversations})

# 07_judge.py in two parts: first everything up to the cell that runs the judge, then that cell.
# In between, the canned answers take the place of the model.
with open(os.path.join(SECTIONS, "07_judge.py"), encoding="utf-8") as f:
    definitions, run_cell = f.read().split("# %%\nJUDGE_SCORES_PATH")
run_cell = "JUDGE_SCORES_PATH" + run_cell
exec(compile(definitions, "07_judge.py, definitions", "exec"), nb)

calls = []      # every prompt the fake judge got
behaviour = "good"


def fake_judge(messages):
    """Canned answers. `behaviour` sets what the first answer looks like."""
    calls.append([dict(m) for m in messages])
    yes_no = '"yes" or "no"' in messages[0]["content"]
    good = '<JSON>\n{"score": ' + ('"yes"' if yes_no else "4") + ', "explanation": "It fits."}\n</JSON>'
    second_try = len(messages) == 4
    if behaviour == "good" or (behaviour == "bad_then_good" and second_try):
        return good
    return "The reply is fine, I would say 4 out of 5."     # no JSON at all


nb["ask_judge"] = fake_judge
parse, judge_reply, judge_prompt, judge_input = nb["parse_judge_answer"], nb["judge_reply"], nb["judge_prompt"], nb["judge_input"]

# ---- 1. what the judge gets to see ----
record = conversations[1]       # dialogue 508 with Expert B
text = judge_input(record)
assert record["history"][-1]["text"] in text and record["final_reply"] in text
assert all(sentence in text for sentence in record["gold_reviews"])
assert record["messages"][1]["text"] not in text                    # not the messages between the agents
assert "Expert" not in text and "Beginner" not in text              # not which Expert it was
for criterion, question in nb["JUDGE_CRITERIA"].items():
    prompt = judge_prompt(criterion)
    assert question in prompt and "<JSON>" in prompt and "</JSON>" in prompt
    assert ('"yes" or "no"' in prompt) == (criterion == "fulfilled")
    assert ("from 1 to 5" in prompt) == (criterion != "fulfilled")

# ---- 2. reading the answer ----
READ = [  # (answer of the judge, criterion, score we expect)
    ('<JSON>{"score": 5, "explanation": "x"}</JSON>', "appropriateness", 5),
    ('<JSON>\n{\n  "score": "3",\n  "explanation": "x"\n}\n</JSON>', "aspect_accuracy", 3),
    ('Here is my answer:\n<JSON>{"score": 1, "explanation": "x"}</JSON>\nI hope it helps.', "sentiment_accuracy", 1),
    ('{"score": 2, "explanation": "tags are missing"}', "appropriateness", 2),
    ('<JSON>{"score": 4, "explanation": "the closing tag is missing"}', "appropriateness", 4),
    ('<JSON>{"score": "Yes", "explanation": "x"}</JSON>', "fulfilled", 1),
    ('<JSON>{"score": "no", "explanation": "x"}</JSON>', "fulfilled", 0),
    ('<JSON>{"score": 6, "explanation": "x"}</JSON>', "appropriateness", None),
    ('<JSON>{"score": 0, "explanation": "x"}</JSON>', "appropriateness", None),
    ('<JSON>{"score": 4.5, "explanation": "x"}</JSON>', "appropriateness", None),
    ('<JSON>{"score": "yes", "explanation": "x"}</JSON>', "appropriateness", None),
    ('<JSON>{"score": 3, "explanation": "x"}</JSON>', "fulfilled", None),
    ('<JSON>{"score": true, "explanation": "x"}</JSON>', "fulfilled", None),
    ('<JSON>{"explanation": "no score"}</JSON>', "appropriateness", None),
    ('<JSON>{"score": 4, "explanation": "cut off', "appropriateness", None),
    ('<JSON>[4]</JSON>', "appropriateness", None),
    ("I give it a 4.", "appropriateness", None),
    ("", "appropriateness", None),
]
for raw, criterion, expected in READ:
    score, explanation = parse(raw, criterion)
    assert score == expected, (raw, criterion, score)
    if expected is None:
        assert explanation == raw       # an answer we cannot read is kept as it is

# ---- 3. the second try ----
calls.clear()
assert judge_reply(record, "appropriateness") == (4, "It fits.", 1) and len(calls) == 1
behaviour = "bad_then_good"
calls.clear()
assert judge_reply(record, "fulfilled") == (1, "It fits.", 2) and len(calls) == 2
assert [m["role"] for m in calls[1]] == ["system", "user", "assistant", "user"]     # the judge sees its first answer
behaviour = "bad"
calls.clear()
score, explanation, tries = judge_reply(record, "appropriateness")
assert score is None and tries == 2 and len(calls) == 2 and "4 out of 5" in explanation

# ---- 4. the run: every conversation, every question, saved, and nothing asked twice ----
behaviour = "good"
calls.clear()
exec(compile(run_cell, "07_judge.py, run", "exec"), nb)
n_questions = len(nb["JUDGE_CRITERIA"])
assert len(calls) == len(conversations) * n_questions == 48
answers, scores = nb["judge_answers"], nb["judge_scores"]
assert len(answers) == 48 and answers["score"].notna().all() and (answers["tries"] == 1).all()
assert len(scores) == 12 and list(scores.columns) == ["dialogue_id", "expert"] + list(nb["JUDGE_CRITERIA"])
assert (scores["fulfilled"] == 1).all() and (scores["appropriateness"] == 4).all()

calls.clear()
exec(compile(run_cell, "07_judge.py, run", "exec"), nb)       # a second run asks nothing
assert len(calls) == 0 and len(nb["judge_answers"]) == 48

path = nb["JUDGE_SCORES_PATH"]
answers.iloc[:40].to_csv(path, index=False)                   # a run that was stopped: the last 8 answers are missing
behaviour = "bad"
exec(compile(run_cell, "07_judge.py, run", "exec"), nb)       # it goes on where it stopped, and these 8 cannot be read
assert len(calls) == 8 * 2 and len(nb["judge_answers"]) == 48
assert nb["judge_answers"]["score"].isna().sum() == 8 and len(nb["judge_scores"]) == 12

calls.clear()
nb["USE_SAVED_RESULTS"] = True                                # with saved results the judge is not called at all
exec(compile(run_cell, "07_judge.py, run", "exec"), nb)
assert len(calls) == 0 and len(nb["judge_answers"]) == 48

print(f"OK: {len(READ)} answers read as expected, the second try works, 48 answers saved and none asked twice")
