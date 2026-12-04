# results/pilot/

The test runs and what we learned from them.

| File | What it is |
| --- | --- |
| `pilot1_output.txt` | The printed output of the first pilot (`pilot/pilot.ipynb` on Kaggle). 17 of 24 conversations, the rest was cut off by the PDF print. It is model output, so it holds a few characters that are not on a keyboard |
| `pilot1-findings.md` | What the first pilot showed, question by question |
| `pilot2_conversations.jsonl` | Second pilot (`pilot/pilot_v2.py`): 3 dialogues with Expert A and three candidates for Expert B. Older file format (it has a `hidden` field) |
| `pilot3a_conversations.jsonl` | 5 dialogues x 2 Experts, with a first message written by the model. Kept as the evidence for why message 1 became fixed text |
| `pilot3b_conversations.jsonl` | 6 dialogues x 2 Experts, made with the notebook section files. Expert A still had numbered reviews |
| `pilot3_conversations.jsonl` | 6 dialogues x 2 Experts with the setup of the full run. **This file has the final format.** Build the metrics and the judge on it |
| `pilot2-findings.md` | What pilots 2 and 3 showed: the choice of Expert B, why message 1 is fixed text, what is still weak |

All of these are test runs on six hand-picked dialogues. None of their numbers goes into the results section. The results come from the full run, `results/conversations.jsonl`.
