"""Run notebook/sections/06_metrics.py and part 6.1 of 09_results.py on the file of the full run.

No model is needed. Every number the two sections give is counted here a second time, straight from the
lines of results/conversations.jsonl, and the two counts have to agree. The numbers that Goktug's session
counted with check_results.py on 4 Dec stand below as a third count.

    python notebook/tests/test_full_run.py                 (from the top folder of the repo)
    python notebook/tests/test_full_run.py figure.png      (also saves the figure of 6.1, to look at it)
"""
import json
import os
import statistics
import sys
import tempfile

import pandas as pd

os.environ["MPLBACKEND"] = "Agg"    # draw the figure without a window
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from load_sections import load  # noqa: E402

FULL_RUN_FILE = os.path.join("results", "conversations.jsonl")
with open(FULL_RUN_FILE, encoding="utf-8") as f:
    conversations = [json.loads(line) for line in f if line.strip()]

# What the other sections give to 06 and 09. The later parts of 09 need judge scores and a sheet.
# They are not tested here, so the judge scores are made up (4, 4, 4, yes) and the sheet is empty.
names = ["appropriateness", "aspect_accuracy", "sentiment_accuracy", "fulfilled"]
judge_scores = pd.DataFrame([{"dialogue_id": r["dialogue_id"], "expert": r["expert_version"], "appropriateness": 4,
                              "aspect_accuracy": 4, "sentiment_accuracy": 4, "fulfilled": 1} for r in conversations])
nb = load(["06_metrics.py", "09_results.py"],
          {"conversations": conversations, "MAX_MESSAGES": 7, "os": os, "judge_scores": judge_scores,
           "JUDGE_CRITERIA": dict.fromkeys(names, ""), "YES_NO_CRITERIA": names[3:], "SCORE_CRITERIA": names[:3],
           "key_rows": [], "HUMAN_DIR": tempfile.mkdtemp()})
metrics, summary, stops, pairs, found = nb["metrics"], nb["summary"], nb["stops"], nb["pairs"], nb["found"]


def second_count(expert, field):
    """The mean of one field of the saved lines for one Expert, counted without the sections."""
    return statistics.mean(r[field] for r in conversations if r["expert_version"] == expert)


# ---- 1. the table has every conversation, and every dialogue has its pair ----
assert len(metrics) == 120 and metrics["dialogue_id"].nunique() == 60 and len(pairs) == 60
assert sorted(metrics["domain"].value_counts().to_dict().items()) == [("hotel", 60), ("restaurant", 60)]

# ---- 2. the means of the table against the second count ----
for column, field in [("tokens", "n_new_tokens"), ("expert_prompt_tokens", "expert_prompt_tokens"),
                      ("seconds", "seconds"), ("messages", "n_messages")]:
    for expert in ["A", "B"]:
        assert summary.loc[column, expert + " mean"] == round(second_count(expert, field), 1), (column, expert)

# ---- 3. the third count: what check_results.py printed for this file on 4 Dec ----
assert round(summary.loc["tokens", "A mean"]) == 120 and round(summary.loc["tokens", "B mean"]) == 106
assert round(summary.loc["expert_prompt_tokens", "A mean"]) == 1236
assert round(summary.loc["expert_prompt_tokens", "B mean"]) == 560
assert summary.loc["seconds", "A mean"] == 10.3 and summary.loc["seconds", "B mean"] == 8.1

# ---- 4. how the conversations stopped: all by the answer tag, in 3 messages, no format problem ----
assert list(stops["conversations"]) == [60, 60] and list(stops["stopped_by_tag"]) == [60, 60]
assert list(stops["stopped_by_cap"]) == [0, 0] and list(stops["format_problem"]) == [0, 0]
assert (metrics["messages"] == 3).all()
assert all(len(r["messages"]) == 3 and r["stop_reason"] == "answer_tag" for r in conversations)

# ---- 5. the difference per dialogue: the two counting columns and the ties add up to 60 ----
tokens = {(r["dialogue_id"], r["expert_version"]): r["n_new_tokens"] for r in conversations}
b_lower = sum(tokens[i, "B"] < tokens[i, "A"] for i in pairs.index)
b_higher = sum(tokens[i, "B"] > tokens[i, "A"] for i in pairs.index)
assert summary.loc["tokens", "dialogues with B lower"] == b_lower
assert summary.loc["tokens", "dialogues with B higher"] == b_higher
assert summary.loc["expert_prompt_tokens", "dialogues with B higher"] == 0    # 10 sentences are never more than all reviews

# ---- 6. what Expert B's 10 sentences held of the relevant sentences ----
shares = []
for r in conversations:
    if r["expert_version"] == "B":
        assert len(r["retrieved_sentences"]) <= 10
        shares.append(sum(s in r["retrieved_sentences"] for s in r["gold_reviews"]) / len(r["gold_reviews"]))
assert abs(found.mean() - statistics.mean(shares)) < 1e-9
assert (found == 1).sum() == sum(s == 1 for s in shares) and (found == 0).sum() == sum(s == 0 for s in shares)
assert metrics[metrics["expert"] == "A"]["gold_found"].isna().all()

if len(sys.argv) > 1:
    nb["plt"].figure(1).savefig(sys.argv[1], dpi=110)    # figure 1 is the one of the counted metrics
    print("figure saved as", sys.argv[1])

print("OK: on", FULL_RUN_FILE, "the sections and the second count agree")
print(summary.to_string())
print(stops.to_string())
print(f"tokens: B lower in {b_lower} dialogues, higher in {b_higher}, equal in {60 - b_lower - b_higher}")
print(f"Expert B's sentences held {found.mean():.1%} of the relevant sentences on average: "
      f"all in {(found == 1).sum()} of {len(found)} dialogues, none in {(found == 0).sum()}")
missed = metrics[(metrics["expert"] == "B") & (metrics["gold_found"] == 0)]["dialogue_id"].tolist()
print("dialogues where it held none:", missed)
