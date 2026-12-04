# Notes for section 5, running the conversations (`05_run.py`). Writer: Dan (decided by Goktug on 4 Dec). Code owner: Goktug

## What the code does

- `run_all_conversations` goes through the 60 dialogue ids and runs each with Expert A and Expert B: 120 conversations.
- Before every conversation the seed is set to `SEED` plus the dialogue id (same for both Experts) and saved in the record. Reason: without it the text of a conversation depends on what ran before it, and a single conversation could not be made again.
- After every conversation one line is written to `results/conversations.jsonl`. If the notebook stops, the next start skips what is already in the file.
- With `USE_SAVED_RESULTS = True` nothing is generated. The file is read from the machine, or downloaded from our GitHub repo if it is not there.
- The first two conversations are printed so the reader sees one real example of each Expert.

## Numbers

- 60 dialogues, 30 hotel and 30 restaurant, test split, seed 3407 (Dan's section 3 explains the choice).
- 120 conversations, well above the 50 the assignment asks for.
- Time, measured in the full run on Kaggle (4 Dec): the whole notebook took 19.4 minutes, the 120 conversations about 18.5 of them. Per conversation: 10.3 seconds with Expert A, 8.1 with Expert B (mean of the `seconds` field). Source: `results/conversations.jsonl` and `results/full_run_kaggle_log.json`.
- The full run: 120 of 120 conversations ended by the answer tag after 3 messages, no format problem. Mean new tokens 120 (A) and 106 (B). Mean Expert prompt 1,236 tokens (A) and 560 (B). Longest message 109 tokens. Counted with `python notebook/tests/check_results.py`.

## What is saved per conversation

The list of fields is in `notebook/README.md`. For the text: the dialogue, both agents' messages with their token counts, the final reply, how it stopped, the Expert's prompt size, for Expert B the sentences it got, plus the dataset's reference answer and relevant sentences for the evaluation.

## Things to say in the text

- Both Experts answer the same 60 dialogues with the same first message. So the comparison is paired.
- The agents never see the dataset's relevant sentences or the reference answer. They are saved next to the conversation for the judge and for us.
- The graders can run everything again, or load our file. Say which of the two the handed-in notebook does (open question to the TAs, `docs/ta-questions.md`, question 4).

## Not checked

- `SAVED_RESULTS_URL` points to `results/conversations.jsonl` on `main`. The file does not exist until the full run is merged, and the repo has to be public for the download to work. The download path was not run.
- A full run on Kaggle with these section files. Only 6 dialogues on a CPU so far.
