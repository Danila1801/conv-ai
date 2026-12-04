"""Test notebook/sections/06_metrics.py and the first part of 09_results.py on a saved conversations file.

No model is needed. The sections run on results/pilot/pilot3_conversations.jsonl, which has the final
format (6 dialogues, each with Expert A and Expert B). The numbers we check were counted by hand in that file.

    python notebook/tests/test_metrics.py                  (from the top folder of the repo)
    python notebook/tests/test_metrics.py figure.png       (also saves the figure, to look at it)
"""
import json
import os
import sys

os.environ["MPLBACKEND"] = "Agg"    # draw the figure without a window
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from load_sections import load  # noqa: E402

PILOT_FILE = os.path.join("results", "pilot", "pilot3_conversations.jsonl")
with open(PILOT_FILE, encoding="utf-8") as f:
    conversations = [json.loads(line) for line in f if line.strip()]



def start(records):
    """What the other sections give to 06 and 09: the conversations, the cap on the number of messages,
    and (for the later parts of 09) judge scores and the sheet. The judge scores here are made up: 4, 4, 4, yes."""
    import tempfile

    import pandas as pd
    judge_scores = pd.DataFrame([{"dialogue_id": r["dialogue_id"], "expert": r["expert_version"], "appropriateness": 4,
                                  "aspect_accuracy": 4, "sentiment_accuracy": 4, "fulfilled": 1} for r in records])
    names = ["appropriateness", "aspect_accuracy", "sentiment_accuracy", "fulfilled"]
    return {"conversations": records, "MAX_MESSAGES": 7, "os": os, "judge_scores": judge_scores,
            "JUDGE_CRITERIA": dict.fromkeys(names, ""), "YES_NO_CRITERIA": names[3:], "SCORE_CRITERIA": names[:3],
            "key_rows": [], "HUMAN_DIR": tempfile.mkdtemp()}


nb = load(["06_metrics.py", "09_results.py"], start(conversations))
metrics, summary, stops, pairs = nb["metrics"], nb["summary"], nb["stops"], nb["pairs"]

# 06: one row per conversation
assert len(metrics) == 12 and metrics["dialogue_id"].nunique() == 6
row = metrics[(metrics["dialogue_id"] == 508) & (metrics["expert"] == "A")].iloc[0]
assert (row["messages"], row["tokens"], row["beginner_tokens"], row["expert_tokens"]) == (3, 152, 60, 92)
assert row["expert_prompt_tokens"] == 1199 and row["stopped_by_tag"] and not row["format_problem"]
assert metrics[metrics["expert"] == "A"]["gold_found"].isna().all()         # nothing to count for Expert A
found = metrics[metrics["expert"] == "B"].set_index("dialogue_id")["gold_found"]
assert found[508] == 1.0 and found[1143] == 0.75 and found[2122] == 0.0     # 4 of 4, 3 of 4, 0 of 5

# 09: the table per Expert and the difference per dialogue
assert len(pairs) == 6
tokens_a = [152, 147, 87, 92, 116, 145]
tokens_b = [91, 107, 98, 54, 95, 118]
assert summary.loc["tokens", "A mean"] == round(sum(tokens_a) / 6, 1)
assert summary.loc["tokens", "B mean"] == round(sum(tokens_b) / 6, 1)
assert summary.loc["tokens", "mean of B - A"] == round((sum(tokens_b) - sum(tokens_a)) / 6, 1)
assert summary.loc["tokens", "dialogues with B lower"] == 5 and summary.loc["tokens", "dialogues with B higher"] == 1
assert summary.loc["messages", "A mean"] == 3 and summary.loc["messages", "B mean"] == 3
assert list(stops["stopped_by_tag"]) == [6, 6] and list(stops["stopped_by_cap"]) == [0, 0]

if len(sys.argv) > 1:
    nb["plt"].figure(1).savefig(sys.argv[1], dpi=110)    # figure 1 is the one of the counted metrics
    print("figure saved as", sys.argv[1])

# a dialogue with only one of its two conversations is left out of the pairs, not counted as a zero
nb = load(["06_metrics.py", "09_results.py"], start(conversations[:-1]))
assert len(nb["metrics"]) == 11 and len(nb["pairs"]) == 5

print("OK: 06_metrics.py and 09_results.py give the numbers counted by hand in", PILOT_FILE)
print(summary.to_string())
