# Notes for section 5.3, the LLM judge (`07_judge.py`). Writer and code owner: Dan

Working material, not part of the hand-in. Facts for the two text cells. The text itself is Dan's, in his own words.

The decisions are in `DESIGN.md`, section 8 (the judge) and section 4 (the model). Read both first. This file says how the code carries them out.

## Part 1: what the judge is and what it answers

- Model: `Qwen/Qwen2.5-3B-Instruct`. It is the second model of the course notebooks (`get_qwen2_model` in Notebook 3). It is not the model of the agents (Qwen3-1.7B).
- Why another model than the agents: `DESIGN.md`, section 4, point 4, with the Evaluation lecture (13 Nov, PDF page 49) and Bavaresco et al. 2025 behind it. **Dan's session did not open these sources on 4 Dec.** `DESIGN.md` marks them as checked by Goktug's session. Open the page yourself before you cite it.
- The judge answers four questions about the final reply (`JUDGE_CRITERIA` in the cell):

| Name | Question in the prompt | Answer |
| --- | --- | --- |
| `appropriateness` | Is the reply fluent, and does it fit naturally after the user's last message, as a turn of the service that speaks to the user? | 1 to 5 |
| `aspect_accuracy` | Does the reply give relevant and useful information about the thing the user asked about? | 1 to 5 |
| `sentiment_accuracy` | Does the share of positive and negative opinion in the reply match the review sentences? | 1 to 5 |
| `fulfilled` | Does the reply answer what the user asked, and does what it says agree with the review sentences? | yes or no |

- The first three are the criteria of the human evaluation in the dataset paper (Zhao et al. 2023), in the group's words (`DESIGN.md`, section 8). The fourth is what the assignment asks for: "how often the request was fulfilled".
- Each question is written so that a higher score is better. So one scale fits all three: 1 = not at all, 2 = mostly not, 3 = partly, 4 = mostly, 5 = fully.
- **One thing that is Dan's call.** Goktug's session saw that the replies in the test run read like a report ("Several reviews mention...") and asked whether the judge needs a fifth question: does the reply speak to the user. The code does not add a fifth question. It adds the words "as a turn of the service that speaks to the user" to the appropriateness question. Reason: a fifth question is 120 more judge calls and 30 more ratings for each of us on Sunday, and "fits naturally after the user's last message" already covers it. If you want the fifth question, or the words out, say so before the judge runs on the full run.
- What the judge sees (`judge_input`): the dialogue with the user, the review sentences that the dataset marks as relevant, and the final reply.
- What it does not see: which Expert was used, the messages between the agents, the reference answer, and the other reviews of the place.
- One question per call, so 4 calls per conversation. For 120 conversations that is 480 calls.

## Part 2: how one call works, and what is saved

- The system prompt (`judge_prompt`) has the same build as the judge prompt of Notebook 3 (`query_qwen_as_a_judge`): role, task, output format with `<JSON>` tags. Ours also says what the judge gets, and it asks for one question only.
- The answer is one JSON object: `"score"` and `"explanation"` (one short sentence). The score comes first. The judge does not reason step by step before it scores (`DESIGN.md`, section 8, point 5).
- Greedy decoding (`do_sample=False`): the same input always gives the same answer, so the scores can be made again. Notebook 3 calls `generate` without this, so its judge samples. This is a difference to Notebook 3, and the reason is in `DESIGN.md`, section 4, point 5.
- Reading the answer (`parse_judge_answer`): the object inside the tags, as in Notebook 3. If the tags are missing, any `{...}` in the answer. The score has to be exactly 1, 2, 3, 4 or 5, or yes or no for the last question. Everything else counts as "cannot be read".
- The second try (`judge_reply`): `DESIGN.md` says we ask once more. With greedy decoding the same question would give the same answer again. So the second try shows the judge its own answer and says it could not be read. After two tries the score stays empty. The column `tries` says how often we needed the second try.
- Saved in `results/judge_scores.csv`, one row per conversation and question: `dialogue_id`, `expert`, `criterion`, `score`, `explanation`, `tries`. For `fulfilled`, 1 is yes and 0 is no. If the answer could not be read, `score` is empty and `explanation` holds the whole answer.
- `run_judge` adds each answer to the file right away and skips what is already there. So a run that stops can go on. To judge everything again, delete the file first.
- `USE_SAVED_RESULTS = True` loads the file and does not call the judge (it downloads the file from our GitHub repo if it is not on the machine). `False` runs the judge.
- `judge_scores` is the same data with one row per conversation and one column per question. The results section and the choice of the conversations we rate ourselves use this table.

## What a grader could ask

- Why does the judge only see the relevant review sentences and not all reviews? It keeps the prompt short for a small model, and these sentences are what the dataset says the answer should be built on. Weak point: a reply that says something true from another review cannot be checked by the judge.
- Why 1 to 5 and not 0.0 to 1.0 as in Notebook 3? We rate the same conversations by hand, and nobody can rate "0.73" (`DESIGN.md`, section 8, point 3).
- Why one question per call? Short prompts for a small model, and the scores of one question cannot colour the next (`DESIGN.md`, section 8, point 4).
- Can the judge be trusted? That is what section 5.4 and 6.3 are for: we rate 30 conversations ourselves and compare. The Evaluation lecture names the known biases of LLM judges (see `docs/evidence.md`, row 22).
- Is the explanation used? Not for a number. We read it when we look at single conversations, to see whether a score has the right reason.
- Does the judge know which Expert wrote the reply? No. `judge_input` gives it only the dialogue, the review sentences and the reply. The test checks that the words "Expert" and "Beginner" are not in it.

## Checked and not checked (4 Dec)

- `python notebook/tests/test_judge.py` passes. No model, canned answers. It checks what the judge gets to see, 18 kinds of answers (with tags, without tags, text around the tags, score as text, score out of range, broken JSON, no JSON), the second try, the saved file, that nothing is asked twice, that a stopped run goes on, and that saved results are loaded without a call.
- Real model: see "First run with the real model" below.
- Not checked: the full run. `results/judge_scores.csv` does not exist yet.

## First run with the real model

(Filled in by Dan's session when the Kaggle run of `notebook/run_judge.ipynb` on the pilot 3 file is back.)
