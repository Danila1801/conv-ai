# Notes for section 5.2, counted metrics (`06_metrics.py`). Writer and code owner: Dan

Working material, not part of the hand-in. Facts for the text cell. The text itself is Dan's, in his own words.

## Part 1: what the cell counts, and how

The cell makes one table, `metrics`, with one row per conversation. It reads the list `conversations` that `05_run.py` loads. Nothing is run again, everything is counted from the saved file.

| Column | What it is | Where it comes from |
| --- | --- | --- |
| `messages` | number of messages until the conversation stopped | `n_messages` of the saved record, counted by the loop in `04_methodology.py` |
| `tokens` | tokens the model wrote in the whole conversation | `n_new_tokens` of the record |
| `beginner_tokens`, `expert_tokens` | the same, per agent | sum of `new_tokens` over the messages of that agent |
| `expert_prompt_tokens` | size of the Expert's longest prompt in the conversation | `expert_prompt_tokens` of the record. It includes the dialogue that the Beginner quotes |
| `stopped_by_tag` | True if the Beginner ended with the answer tag, False if the cap ended it | `stop_reason` is `answer_tag` or `cap` |
| `format_problem` | True if a message broke the format | a message has `format_ok` false when the Expert wrote an `<answer>` (code cuts it out), or when the last message at the cap had no tag |
| `gold_found` | for Expert B: share of the relevant review sentences that was among the 10 sentences it got | `gold_reviews` against `retrieved_sentences`, compared as exact text. Empty for Expert A, which gets all reviews |
| `seconds` | time of the conversation | only as information, it depends on the machine |

Facts about the counting:

- Tokens are counted with the tokenizer of the model, in `generate` in `02_setup.py` (the length of the new token ids). They are not words.
- Message 1 is fixed text written by code. It has 0 new tokens. So `beginner_tokens` is what the Beginner model wrote after message 1.
- The Beginner's tokens include the tokens of `<answer>` and `</answer>`. This is the same for both Experts, so it does not change the comparison.
- Possible numbers of messages: 3, 5 or 7. The Beginner writes the odd messages and only the Beginner can end the conversation. The cap is `MAX_MESSAGES = 7`.
- The two `assert` lines check the saved file: the tokens of the two agents add up to the total, and no conversation is in the file twice.

## Why these metrics

- The assignment names them: "turns before completion, length in tokens" (`docs/project-brief.md`, requirement R5a).
- `DESIGN.md`, section 7, is the group's decision and has the course link: the Evaluation lecture (13 Nov, PDF pages 5 and 6) names task success rate and dialogue efficiency for task-oriented dialogue and counts turns. Also Jurafsky and Martin (appendix on frame-based dialogue systems) and Deriu et al. 2021 (section 3.4). **Dan's session did not open these three sources on 4 Dec.** `DESIGN.md` marks them as checked by Goktug's session. Open the page yourself before you cite it.
- Counting tokens is our own extension of "length": two conversations with 3 messages each can still differ a lot in how much text was written.
- The Expert's prompt size is counted because that is where A and B differ in cost: A reads all reviews of the place, B reads 10 sentences.
- `gold_found` tells how much of the relevant text the retrieval of Expert B found. Goktug's session asked for it: it can explain where Expert B is worse.

## What a grader could ask

- Why tokens and not words? Tokens are the unit the model works in and the unit of cost. The count comes from the same tokenizer for both Experts.
- Why does message 1 count 0 tokens? No model wrote it. It is the dialogue quoted by code plus one fixed question.
- Why is the number of turns not enough? In the full run all 120 conversations have 3 messages. The turns are the same for both Experts, the tokens are not: 119.8 new tokens per conversation with Expert A, 105.6 with Expert B (`09_results.md`, part 1).
- Is `seconds` a result? No. It depends on the machine and on what else runs. We show it as information only.
- How exact is `gold_found`? It compares the sentence text exactly. Both lists come from the same sentences of the dataset, so the same sentence has the same text. Tested on the test-run file: 4 of 4, 3 of 4 and 0 of 5 for dialogues 508, 1143 and 2122, as counted by hand.

## The table on the full run (4 Dec)

The full run is `results/conversations.jsonl`: 60 dialogues (30 hotel, 30 restaurant), each with Expert A and Expert B, so `metrics` has 120 rows. What the columns hold there:

| Column | In the full run |
| --- | --- |
| `messages` | 3 in all 120 rows |
| `tokens` | from 40 to 177 per conversation. Mean 119.8 with Expert A, 105.6 with Expert B |
| `beginner_tokens` | mean 53.7 (A) and 49.5 (B) |
| `expert_tokens` | mean 66.1 (A) and 56.1 (B) |
| `expert_prompt_tokens` | mean 1235.5 (A) and 559.5 (B) |
| `stopped_by_tag` | True in all 120 rows |
| `format_problem` | False in all 120 rows |
| `gold_found` | Expert B only: mean 80.7%. 1.0 in 33 of 60 dialogues, between 0.5 and 1 in 21, below 0.5 in 6, of which 0.0 in 2 (dialogues 862 and 5345) |
| `seconds` | mean 10.3 (A) and 8.1 (B), on a Kaggle T4 GPU |

How to get these numbers again: `python notebook/tests/test_full_run.py` prints the table of 6.1 and the lines about `gold_found`.

## Checked and not checked (4 Dec)

- `python notebook/tests/test_metrics.py` runs this section and the first part of `09_results.py` on `results/pilot/pilot3_conversations.jsonl` (6 dialogues x 2 Experts) and compares with numbers counted by hand. It passes.
- `python notebook/tests/test_full_run.py` runs the same on the full run. Every mean is counted a second time straight from the lines of the file, and both counts agree. They also agree with what `notebook/tests/check_results.py` (Goktug's session) prints for the file: 120 and 106 new tokens, 1236 and 560 prompt tokens, 10.3 and 8.1 seconds.
- Not checked by a person: nobody has read the 120 rows one by one.
