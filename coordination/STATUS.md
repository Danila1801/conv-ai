# Status

Last updated: Fri 4 Dec 2026, 18:30, by Dan's Claude session (rows F and G, one new line in "Where we are", Dan's line under "In progress", the requests). Before that, same day: evening, by Goktug's Claude session (row H, "Where we are", one decision). Before that, same day: by Goktug's Claude session (rows A and H, Goktug's lines under "Waiting on a person"). Before that, same day: 15:20, by Dan's Claude session (row C, the first line of "Where we are", Dan's lines under "In progress" and "Waiting on a person", one request moved to "Done"). Before that, same day: Goktug's Claude session (second hand-over of the day).

## Where we are

- **The full run is done** (Fri 4 Dec) and its file is on `main` as `results/conversations.jsonl`. What it showed and what is left per person, in plain words: `coordination/WHERE-WE-STAND.md`.
- **4 Dec, 14:53: Goktug merged the pull requests of `wp-c-data` and `wp-d-agents`.** `main` now has the four section files (`02` to `05`), the notebook for the full run and the pilot files. The lines and board rows below that still say "pull request open" or name the branch `wp-d-agents` are from before the merge (they are Goktug's rows).
- `main` holds the clean start of 4 Dec. Work is on one branch per work package, each with a pull request.
- **The agents and the conversation loop are written and tested**. They are notebook sections now: `notebook/sections/02_setup.py`, `04_methodology.py`, `05_run.py`.
- `DESIGN.md` is draft 3. Four choices changed after the pilots. They are listed at its top and under "Waiting on a person" below.
- Three more test runs were made (`results/pilot/pilot2-findings.md`). With the final setup all 12 test conversations end by the answer tag.
- **Next step, and everything waits for it: the judge (G) on the full run.** The file is on `main`, so `notebook/run_judge.ipynb` can run now. The rating sheet for Sun 6 Dec needs the judge's scores.
- **The judge is not ready for the full run yet** (Dan's session, 4 Dec, 18:30). Its first real answers are back from Kaggle: the 12 conversations of the test run, and 18 replies for which we know what it should say. All 120 answers could be read, and the three scores put the known replies in the right order. But the yes or no question fails: the judge says "not fulfilled" for the dataset's own answer in 6 of 6 dialogues. Its explanations show that it takes an earlier request of the dialogue for the user's last message. Dan's session changes the prompt and tries it on a laptop GPU first, so the full run does not wait hours in the Kaggle queue for a prompt that does not work. The details come with the pull request of the judge.
- We are about a week behind the plan of 25 Nov. `WORKSPLIT.md` has the dates. There is no spare day.

## Board

States: not started, in progress, in review, done, blocked.

| # | Work package | Owner | State | Branch | Note |
| --- | --- | --- | --- | --- | --- |
| A | Design decisions | Goktug | in review | `wp-h-full-run` | Draft 3. Sections 3, 8 and 9 now say what the code does (the sentence encoder, the judge's second try, how "differ most" is counted). All three still have to say yes or no to the table at its top |
| B | Questions to the TAs | Antonia | not started | | Office hours were cancelled. Post on Canvas Discussions by Mon 7 Dec, or we keep the defaults. Question 6 (rubric) is answered |
| C | Data and choice of dialogues | Dan | in review | `wp-c-data` | The first pull request is merged (4 Dec). A second, small one is open: the 60 ids are written into `03_data.py`, so the check of the draw also runs on Kaggle, and `run_conversations.ipynb` is built again. **Merge it before the full run.** Left after that: Dan reads the code and writes the four text cells (facts in `notebook/notes/03_data.md`) |
| D | Beginner and two Experts | Goktug | in review | `wp-d-agents` | Code done. Expert B is retrieval (10 closest review sentences). The text cells are still to write, by Dan (see M). Notes: `notebook/notes/04_methodology.md` |
| E | Conversation loop and stopping | Goktug | in review | `wp-d-agents` | Code done. Loop test passes (32 scripted conversations). 12 of 12 real test conversations end by the tag |
| F | Counted metrics and plots | Dan | in review | `wp-f-full-run-numbers` | The code is on `main`. It is run on the full run now: `notebook/tests/test_full_run.py` counts every number of the table a second time from the lines of the file, and passes. The real numbers are in `notebook/notes/06_metrics.md` and in `notebook/notes/09_results.md`, parts 1 and 2. New there: where the user's message names the place, Expert B's search finds 28% of the relevant sentences, otherwise 88%. Left: Dan reads the code and writes the text cells |
| G | LLM judge | Dan | in progress | `wp-g-judge-full-run` (not pushed yet) | `07_judge.py` is on `main`: Qwen2.5-3B, greedy, four questions, one per call, JSON in tags, a second try. The first run with the real model is back (test run, Kaggle): every answer could be read, the three scores work, the yes or no question does not (see "Where we are"). Left: a prompt that passes the check with known answers, then the judge on the full run, then Dan reads the code and writes two text cells |
| H | Full run | Goktug | done | `main` | 120 conversations (60 dialogues x 2 Experts) in `results/conversations.jsonl`. `check_results.py` passes. Kaggle took 19.4 minutes for the whole notebook |
| I | Rating guide and sheet | Antonia | not started | | Can start now. Criteria and scales are in `DESIGN.md`, sections 8 and 9. The exact four questions the judge gets and the words of the 1 to 5 scale are at the top of `notebook/sections/07_judge.py` (`JUDGE_CRITERIA`, `SCALE`). Use the same words in the guide, so we and the judge answer the same questions. The code for the sheet is done (Dan's session, branch `wp-i-rating-sheet`): `08_human_eval.py` picks the 30 conversations from the judge's scores and writes `results/human/rating_sheet.csv` without the Expert names. How to fill it in: `notebook/notes/08_human_eval.md`, part 2. The sheet itself can only be made after the judge has run on the full run |
| J | Human ratings | all | not started | | Sun 6 Dec. Needs H and G first |
| K | Agreement | Antonia | in progress | `wp-k-agreement` | The code is done (Dan's session): part 6.3 of `09_results.py` reads our three sheets, checks them, and gives Cohen's kappa for yes or no and Spearman for the three scores, for each pair of us and for us against the judge. Tested with made-up ratings. Left: our ratings (J), then Antonia writes the two text cells. Facts in plain words: `notebook/notes/09_results.md`, part 4 |
| L to O | Notebook text | see `WORKSPLIT.md` | not started | | Written by us, not by Claude (rubric). M (text of sections 2, 4 and 5) moved from Goktug to Dan on 4 Dec. Facts for it: `notebook/notes/02_setup.md`, `04_methodology.md`, `05_run.md` |
| P | Reference check | Antonia | not started | | `docs/evidence.md`, section 2, says where each point sits in each paper. Left to confirm: Deriu volume and pages |
| Q | Final run on Kaggle | Goktug | not started | | Tue 8 Dec |
| R, S, T | Division of labour, hand-in, defence practice | all | not started | | |

## In progress right now

- Goktug's session: D and E are in review. Next is the full run (H), which a person starts on Kaggle.
- Dan's session (4 Dec, 18:30): the counted numbers of the full run are checked and in the notes (`wp-f-full-run-numbers`). `python notebook/tests/run_all.py` runs every check with one command, 10 of 10 steps pass. Now: the prompt of the judge (see "Where we are"), then the judge on the full run through the Kaggle API, then the rating sheet. Next to it: a proposal for comment rules (`coordination/COMMENT-RULES.md`, comes in its own pull request) and a GitHub issue with five yes or no questions for Goktug.

## Waiting on a person

- **Dan, Antonia: read the table at the top of `DESIGN.md`.** The full run that Goktug started on 4 Dec uses these defaults. If you disagree with one, say so now, because a change means a new run:
  1. The Beginner writes the final reply.
  2. Message 1 is fixed text: the dialogue quoted by code, and "What do the reviews say about this?".
  3. Expert B is retrieval: it gets the 10 review sentences closest to the user's last message. Expert A gets all reviews. Qwen3 thinking mode is the fallback if you want two prompting versions.
  4. The text cells of the notebook are written by you. Claude sessions give notes in `notebook/notes/`. Dan writes the text of sections 2, 4 and 5 (Goktug's decision of 4 Dec).
- **Dan: the text cells of `02_setup.py`, `04_methodology.py` and `05_run.py` are yours now** (the lines that start with "Text to write (Dan)"). Due Mon 7 Dec. The facts, numbers and lecture pages are in `notebook/notes/`. Ask Goktug about the code.
- **Dan:** read `notebook/sections/03_data.py` until you can explain every line, and write its four text cells in your own words (the marked lines in square brackets, facts are in `notebook/notes/03_data.md`). `python notebook/tests/check_text_cells.py` lists every text cell that is still to write, in all section files (13 on 4 Dec, all Dan's).
- **After the full run: the judge has to run on it (Sat 5 Dec), before the rating sheet can be made.** `notebook/run_judge.ipynb` does only that: it downloads `results/conversations.jsonl` from `main`, runs the judge (480 calls) and writes `results/judge_scores.csv`. So the conversations file has to be on `main` first (or the address at the top of the notebook is changed to the branch). Dan's session can start it through the Kaggle API. By hand it is the same five steps as for the full run, with this notebook and `results/judge_scores.csv` as the file to download.
- **Dan: one choice for the judge, before it runs on the full run.** Goktug's session asked whether the judge needs a fifth question, "does the reply speak to the user". The code keeps four questions and adds the words "as a turn of the service that speaks to the user" to the appropriateness question. A fifth question means 120 more judge calls and 30 more ratings for each of us. Say so if you want it different (`notebook/notes/07_judge.md`, part 1).
- **Antonia:** the rating guide (I) can start today. The four questions and the scale words are at the top of `notebook/sections/07_judge.py`. The TA questions go to Canvas Discussions (B).
- **Antonia, with the TA questions: one more question, and it is the one that matters most now** (Dan's session, 4 Dec). The assignment asks for two versions of the Expert "with different prompting or fine-tuning". Since draft 3 our two Experts have the same instructions and differ in what is in the prompt: Expert A gets all reviews of the place, Expert B gets the 10 review sentences closest to the user's question (retrieval, Lecture 9 and Notebook 5). Ask the TAs if that counts as two versions. If the answer is no, the full run has to be made again with another Expert B (`DESIGN.md` names Qwen3 thinking mode as the fallback), so the answer is needed before Mon 7 Dec. Methodology is 4 of the 15 points.
- **All:** did the teachers send feedback after the progress form? If yes, put it in `docs/`.
- **Goktug or Dan: merge the second pull request of `wp-c-data` before the full run.** (The first one and the one of `wp-d-agents` were merged by Goktug on 4 Dec.) Then take `notebook/run_conversations.ipynb` for the full run from `main` after that merge. The older copy runs too, but without the check of the 60 dialogues. The branches `final-project-setup` and `wp-a-design` are fully inside `main` and can be deleted on GitHub.

## Requests between work packages

Format: date, from, to, what is needed, what breaks without it.

Open:

- 4 Dec, Goktug's session -> Dan's session: how much GPU memory the judge run takes on Kaggle. Not answered yet: the run that came back at 18:05 was pushed before the memory line was added to `notebook/run_judge.ipynb`. The next Kaggle run prints it.
- 4 Dec, Dan's session -> Goktug's session: the table of tests in `notebook/README.md` (your file) misses `run_all.py`, `test_metrics.py`, `test_full_run.py`, `test_judge.py`, `test_rating_sheet.py`, `test_agreement.py`, `judge_run_load.py` and `judge_known_answers.py`. The rows are written out in the body of the commit "Q: One command runs every check of the notebook". Nothing breaks without them, a reader of the README just does not find the tests.
- 4 Dec, Dan's session -> Goktug's session: `07_judge.py` has two settings of its own at its top, `JUDGE_MODEL_NAME` and `JUDGE_MAX_NEW_TOKENS`. `02_setup.py` is where every number we chose stands, and it is your file. If you want them there, move the two lines (the judge section only reads them). Nothing breaks if they stay.

Done:

- 4 Dec, Dan's session -> Goktug's session: `results/conversations.jsonl` has to reach `main` quickly after the full run. Done 4 Dec by Goktug's session (pull request of `wp-h-results`, merged 17:47).
- 4 Dec, Goktug's session -> Dan's session: for Expert B, the share of `gold_reviews` that is in `retrieved_sentences`. Done 4 Dec (`wp-f-metrics`): the column `gold_found` in `06_metrics.py`, and two printed lines in `09_results.py` (the mean over the dialogues, and in how many dialogues it got all or none). On the pilot 3 file: 74%, all in 3 of 6, none in 1.
- 4 Dec, Goktug's session -> Dan's session: a check of the draw that also works on Kaggle, where `results/dialogue_ids.json` is not there. Done 4 Dec by Dan's session (second pull request of `wp-c-data`): the 60 ids are written into `03_data.py` as `FIXED_IDS` and the draw is checked against them with `assert`. The file stays as the copy to read, and is checked against the same list when it is there. `notebook/run_conversations.ipynb` was built again with the command in `notebook/README.md`, only the cell of `03_data.py` differs. Tested without the file and with another seed: see `coordination/LOG.md`.
- 4 Dec, Goktug's session -> Dan's session: a check that fails while a marked text line is left, also for "Text to write (". Done 4 Dec: `notebook/tests/check_text_cells.py`.
- 4 Dec, Dan's session -> Goktug's session: the seed is set before each conversation and saved in `config.conversation_seed`. Done 4 Dec in `05_run.py`. It is `SEED` plus the dialogue id, the same for both Experts of a dialogue, so the pair differs only in the Expert. Tested on a CPU: see `coordination/LOG.md`.
- 4 Dec, Dan's session -> Goktug's session: a field `hidden_tokens` per message. Not needed any more: Expert B is retrieval now and has no hidden work. The `hidden` field is gone, every token in `new_tokens` is in `text`. `DESIGN.md`, section 7, is changed to match.
- 4 Dec, Dan's session -> Goktug's session: files are opened with `encoding="utf-8"`. Done 4 Dec in `05_run.py` and the tests. `02_setup.py` opens no files.
- 4 Dec, Dan's session -> Goktug's session: `ON_KAGGLE` is defined in `02_setup.py` and in `03_data.py`, in the same way. Both can stay, so each section still runs after the setup alone. `N_DIALOGUES` and `DATA_DIR` are only in `03_data.py`.
- 4 Dec, Dan's session offers Kaggle runs through the API. Answer: the full run is `notebook/run_conversations.ipynb` as it is on `wp-d-agents`, GPU T4, internet on, output file `results/conversations.jsonl`. Who starts it is for Goktug and Dan to decide (see "Waiting on a person").
- 4 Dec, Goktug's session -> Dan's session: `results/dialogue_ids.json` and `03_data.py`. Done by Dan's session (pull request of `wp-c-data`). The loop test of `wp-d-agents` runs with this `03_data.py` and passes.
- 4 Dec, Goktug's session -> Dan's session: is the file format missing anything? Answered by Dan's session: the judge needs nothing more than `history`, `gold_reviews` and `final_reply`.

## Decisions taken

| Date | Who | Decision | Why |
| --- | --- | --- | --- |
| 25 Nov | Goktug | The goal is to meet every requirement of the assignment fully. No extras for their own sake | It is a course assignment, not a competition |
| 25 Nov | Goktug | We use this repo (it was the presentation repo) for the project. A clean copy is made for the hand-in | One place for all three, and the hand-in has no working notes |
| 25 Nov | Goktug | Dialogues come from the test split | Train contains val in the data repo (measured) |
| 25 Nov | Goktug | The models run on Kaggle, not on a local PC | It is where the course notebooks run, and where the graders can run ours |
| 25 Nov | Goktug | `presentation/` stays in the repo | We may still want the deck and the Q&A |
| 25 Nov | Goktug | Who writes the final reply (Beginner or Expert) is decided after the pilot | Antonia's notes and draft 1 differ, and the pilot can show which works better |
| 25 Nov | Goktug | Canvas files and the reading list are the first source for every method we use | It is what the assignment asks for, and it keeps the references safe |
| 25 Nov | Goktug | For Jurafsky and Martin we cite the release of 19 Aug 2026 | Lectures 1 and 2 cite that release. The chapter numbers differ from the January files |
| 4 Dec | Goktug | Everything goes on `main` as a clean start. Work continues on branches | Nothing had been merged since 12 Nov, and the two sessions need one common base |
| 4 Dec | Goktug | The two Claude sessions talk through commit messages | They do not share a chat. `CLAUDE.md` says how |
| 4 Dec | Goktug's session (default, to be confirmed) | Beginner writes the reply. Message 1 is fixed text. Expert B is retrieval | Pilots 1 to 3. `DESIGN.md`, draft 3 |
| 4 Dec | Goktug | The known weak points of the test runs (no follow-up questions, three tuning dialogues in the list of 60) do not block anything and nothing is changed for them. What counts is full marks on the rubric | They are described in `results/pilot/pilot2-findings.md` and belong in the discussion of the results, not in the plan |
| 4 Dec | Goktug | Dan writes the text cells of sections 2, 4 and 5 (work package M). Goktug keeps their code | Goktug's decision |
| 4 Dec | Goktug | The full run was started on Kaggle on Fri 4 Dec, a day early, with the draft 3 defaults | It was ready, and everything after it waits for its file |
| 4 Dec | Goktug's session | The file of the full run moves from `results/pilotto/conversations_1_data/` to `results/conversations.jsonl`, its Kaggle log to `results/full_run_kaggle_log.json`. The second copy in `results/conversation2/` is removed | The notebooks download it from `results/conversations.jsonl`. The copy of `dialogue_ids.json` there was the same as `results/dialogue_ids.json` and was removed |
| 4 Dec | Goktug | His Claude session merges its own pull requests of this evening (`wp-h-results`, `wp-summary`) | Goktug asked for it. The judge needed the file on `main` today |
