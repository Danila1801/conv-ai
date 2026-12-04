"""Test the judge results (6.2) and the agreement numbers (6.3) of notebook/sections/09_results.py.

No model is needed. 20 made-up dialogues are built from the pilot 3 file, with made-up judge scores, and
three made-up rating files for which the agreement is known:
  - "goktug" rates exactly like "dan": kappa 1 and Spearman 1,
  - "antonia" gives the mirrored score (6 minus Dan's): Spearman -1,
  - "antonia" and "dan" give the same yes or no in 24 of 30 rows, each says yes 15 times: kappa 0.6.

    python notebook/tests/test_agreement.py          (from the top folder of the repo)
"""
import json
import os
import sys
import tempfile

os.environ["MPLBACKEND"] = "Agg"    # draw the figures without a window
import pandas as pd  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from load_sections import load  # noqa: E402

with open(os.path.join("results", "pilot", "pilot3_conversations.jsonl"), encoding="utf-8") as f:
    pilot = [json.loads(line) for line in f if line.strip()]

# 20 dialogues with the ids 1 to 20, each with Expert A and Expert B (the texts are copies of the pilot)
conversations = []
for dialogue_id in range(1, 21):
    for expert in ["A", "B"]:
        source = pilot[2 * (dialogue_id % 6) + (expert == "B")]     # a pilot record of the same Expert
        conversations.append(dict(source, dialogue_id=dialogue_id, expert_version=expert))

# judge scores: Expert A gets 5, 5, 5, yes. Expert B gets 3, 4, 5 and yes in the dialogues with an even id only.
judge_scores = pd.DataFrame(
    [{"dialogue_id": i, "expert": "A", "appropriateness": 5, "aspect_accuracy": 5, "sentiment_accuracy": 5, "fulfilled": 1}
     for i in range(1, 21)] +
    [{"dialogue_id": i, "expert": "B", "appropriateness": 3, "aspect_accuracy": 4, "sentiment_accuracy": 5,
      "fulfilled": int(i % 2 == 0)} for i in range(1, 21)])
criteria = {"appropriateness": "", "aspect_accuracy": "", "sentiment_accuracy": "", "fulfilled": ""}
results_dir = tempfile.mkdtemp()


def run_sections():
    start = load(["03_data.py"], {"SEED": 3407})        # the real data section, for format_history
    start.update({"pd": pd, "RESULTS_DIR": results_dir, "MAX_MESSAGES": 7, "conversations": conversations,
                  "judge_scores": judge_scores, "JUDGE_CRITERIA": criteria, "YES_NO_CRITERIA": ["fulfilled"]})
    return load(["06_metrics.py", "08_human_eval.py", "09_results.py"], start)


# ---- 6.2, and 6.3 while nobody has rated yet ----
nb = run_sections()
summary = nb["judge_summary"]
assert list(summary["A mean"]) == [5, 5, 5, 1] and list(summary["B mean"]) == [3, 4, 5, 0.5]
assert list(summary["mean of B - A"]) == [-2, -1, 0, -0.5]
assert list(summary["dialogues with B lower"]) == [20, 20, 0, 10] and list(summary["dialogues with B higher"]) == [0, 0, 0, 0]
assert nb["by_retrieval"]["conversations"].sum() == 20 and len(nb["by_retrieval"]) == 2
assert nb["missing"] == ["antonia", "dan", "goktug"] and "agreement" not in nb     # no ratings, and no crash

# ---- three filled-in sheets with a known agreement ----
sheet = pd.read_csv(nb["SHEET_PATH"])
dan = sheet.copy()
dan["appropriateness"] = dan["item"] % 5 + 1
dan["aspect_accuracy"] = (dan["item"] * 2) % 5 + 1
dan["sentiment_accuracy"] = (dan["item"] * 3) % 5 + 1
dan["fulfilled"] = ["yes" if item <= 15 else "no" for item in dan["item"]]
antonia = dan.copy()
for name in ["appropriateness", "aspect_accuracy", "sentiment_accuracy"]:
    antonia[name] = 6 - dan[name]
antonia["fulfilled"] = ["Yes " if item <= 12 or item >= 28 else "no" for item in antonia["item"]]   # also: capital and space
for name, table in [("dan", dan), ("goktug", dan), ("antonia", antonia)]:
    table.to_csv(os.path.join(nb["HUMAN_DIR"], f"ratings_{name}.csv"), index=False)

nb = run_sections()
if len(sys.argv) > 1:
    nb["plt"].savefig(sys.argv[1], dpi=110)      # the figure of 6.2, to look at it
agreement = nb["agreement"]
assert list(agreement.index) == ["antonia and dan", "antonia and goktug", "dan and goktug", "we and judge"]
same = agreement.loc["dan and goktug"]
assert same["kappa, fulfilled"] == 1 and same["same answer, fulfilled"] == 1 and same["Spearman, appropriateness"] == 1
mirrored = agreement.loc["antonia and dan"]
assert mirrored["same answer, fulfilled"] == 0.8 and mirrored["kappa, fulfilled"] == 0.6
assert mirrored["Spearman, appropriateness"] == -1 and mirrored["Spearman, sentiment_accuracy"] == -1
assert (nb["ratings"]["we"]["fulfilled"] == nb["ratings"]["dan"]["fulfilled"]).all()      # two of three say what Dan says
assert len(nb["ratings"]["judge"]) == 30 and nb["ratings"]["judge"].notna().all().all()
assert list(nb["experts_compared"].index) == ["A", "B"]
assert nb["experts_compared"]["judge"].loc["A", "appropriateness"] == 5 and nb["experts_compared"]["judge"].loc["B", "appropriateness"] == 3

# ---- a sheet with a value that is not on the scale stops the run and names the rater ----
broken = dan.copy()
broken.loc[3, "aspect_accuracy"] = 7
broken.to_csv(os.path.join(nb["HUMAN_DIR"], "ratings_goktug.csv"), index=False)
try:
    run_sections()
    raise SystemExit("NOT STOPPED: a score of 7 was accepted")
except AssertionError as error:
    assert "goktug" in str(error)

print("OK: the judge's table gives the made-up means, the agreement numbers are 1, -1, 0.8 and 0.6 where they must be,")
print("    missing ratings do not stop the notebook, and a score that is not on the scale does")
print(agreement.to_string())
