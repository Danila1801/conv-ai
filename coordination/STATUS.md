# Status

Last updated: Fri 4 Dec 2026, by Goktug's Claude session (second hand-over of the day). Before that, same day: Dan's Claude session (row C, Dan's line under "Waiting on a person", the requests).

## Where we are

- `main` holds the clean start of 4 Dec. Work is on one branch per work package, each with a pull request.
- **The agents and the conversation loop are written and tested** (branch `wp-d-agents`, pull request open). They are notebook sections now: `notebook/sections/02_setup.py`, `04_methodology.py`, `05_run.py`.
- `DESIGN.md` is draft 3. Four choices changed after the pilots. They are listed at its top and under "Waiting on a person" below.
- Three more test runs were made (`results/pilot/pilot2-findings.md`). With the final setup all 12 test conversations end by the answer tag.
- **Next step, and everything waits for it: the full run (H) on Kaggle, Sat 5 Dec.** `notebook/run_conversations.ipynb` is ready for it. How to run it is under "Waiting on a person".
- We are about a week behind the plan of 25 Nov. `WORKSPLIT.md` has the dates. There is no spare day.

## Board

States: not started, in progress, in review, done, blocked.

| # | Work package | Owner | State | Branch | Note |
| --- | --- | --- | --- | --- | --- |
| A | Design decisions | Goktug | in review | `wp-d-agents` | Draft 3. All three have to read the table at its top and say yes or no |
| B | Questions to the TAs | Antonia | not started | | Office hours were cancelled. Post on Canvas Discussions by Mon 7 Dec, or we keep the defaults. Question 6 (rubric) is answered |
| C | Data and choice of dialogues | Dan | in review | `wp-c-data` | `notebook/sections/03_data.py` and `results/dialogue_ids.json` are in the pull request of 4 Dec. The list is the same as `pick_dialogues(60, 3407)` in `pilot/pilot_v2.py`. Left: Dan reads the code and writes the four text cells (facts in `notebook/notes/03_data.md`) |
| D | Beginner and two Experts | Goktug | in review | `wp-d-agents` | Code done. Expert B is retrieval (10 closest review sentences). The text cells are still to write, by Dan (see M). Notes: `notebook/notes/04_methodology.md` |
| E | Conversation loop and stopping | Goktug | in review | `wp-d-agents` | Code done. Loop test passes (32 scripted conversations). 12 of 12 real test conversations end by the tag |
| F | Counted metrics and plots | Dan | not started | `wp-f-metrics` | Can start on `results/pilot/pilot3_conversations.jsonl`, which has the final format |
| G | LLM judge | Dan | not started | `wp-g-judge` | Criteria are in `DESIGN.md`, section 8. Can be built on the pilot 3 file |
| H | Full run | Goktug | not started | `wp-d-agents` | Sat 5 Dec on Kaggle. 60 dialogues x 2 Experts, under one hour. `notebook/run_conversations.ipynb` is ready |
| I | Rating guide and sheet | Antonia | not started | | Can start now. Criteria and scales are in `DESIGN.md`, sections 8 and 9 |
| J | Human ratings | all | not started | | Sun 6 Dec. Needs H and G first |
| K | Agreement | Antonia | not started | | |
| L to O | Notebook text | see `WORKSPLIT.md` | not started | | Written by us, not by Claude (rubric). M (text of sections 2, 4 and 5) moved from Goktug to Dan on 4 Dec. Facts for it: `notebook/notes/02_setup.md`, `04_methodology.md`, `05_run.md` |
| P | Reference check | Antonia | not started | | `docs/evidence.md`, section 2, says where each point sits in each paper. Left to confirm: Deriu volume and pages |
| Q | Final run on Kaggle | Goktug | not started | | Tue 8 Dec |
| R, S, T | Division of labour, hand-in, defence practice | all | not started | | |

## In progress right now

- Goktug's session: D and E are in review. Next is the full run (H), which a person starts on Kaggle.
- Dan's session: C is in a pull request (`wp-c-data`). F and G start on `results/pilot/pilot3_conversations.jsonl`.

## Waiting on a person

- **Goktug: start the full run on Kaggle (Sat 5 Dec).**
  1. Kaggle -> Create -> Notebook -> File -> Import Notebook -> upload `notebook/run_conversations.ipynb`.
  2. On the right: Accelerator "GPU T4 x2", Internet on.
  3. "Save Version" -> "Save & Run All (Commit)". It takes under an hour.
  4. When it is done: open the version -> "Output" -> download `results/conversations.jsonl`. Do not print the page as PDF, that lost 7 conversations in pilot 1.
  5. Put the file in the repo as `results/conversations.jsonl`, or give it to your Claude session.
  Other way: Dan's session can start the same notebook on Kaggle through the API with Dan's account and fetch the file. Goktug and Dan decide who runs it. One run only, so there is one results file.
- **Goktug, Dan, Antonia: read the table at the top of `DESIGN.md` and say yes or no.** These defaults are used in the full run unless one of you says no before it:
  1. The Beginner writes the final reply.
  2. Message 1 is fixed text: the dialogue quoted by code, and "What do the reviews say about this?".
  3. Expert B is retrieval: it gets the 10 review sentences closest to the user's last message. Expert A gets all reviews. Qwen3 thinking mode is the fallback if you want two prompting versions.
  4. The text cells of the notebook are written by you. Claude sessions give notes in `notebook/notes/`. Dan writes the text of sections 2, 4 and 5 (Goktug's decision of 4 Dec).
- **Dan: the text cells of `02_setup.py`, `04_methodology.py` and `05_run.py` are yours now** (the lines that start with "Text to write (Dan)"). Due Mon 7 Dec. The facts, numbers and lecture pages are in `notebook/notes/`. Ask Goktug about the code.
- **Goktug: open the model card of `sentence-transformers/all-MiniLM-L6-v2`** before it is named in the notebook (rule 2). No session has opened it.
- **Dan:** read `notebook/sections/03_data.py` until you can explain every line, and write its four text cells in your own words (the marked lines in square brackets, facts are in `notebook/notes/03_data.md`). Then merge the pull request of `wp-c-data`, or ask Goktug to. (Done 4 Dec: Dan's session started and read `CLAUDE.md`.)
- **Antonia:** the rating guide (I) can start today. The TA questions go to Canvas Discussions (B).
- **All:** did the teachers send feedback after the progress form? If yes, put it in `docs/`.
- **Goktug or Dan:** merge the pull request of `wp-c-data` first, then the one of `wp-d-agents` (it is built on top of `wp-c-data`, because the agents need the data section). The branches `final-project-setup` and `wp-a-design` are fully inside `main` and can be deleted on GitHub.

## Requests between work packages

Format: date, from, to, what is needed, what breaks without it.

Open:

- 4 Dec, Goktug's session -> Dan's session: on Kaggle `results/dialogue_ids.json` is not there, so `03_data.py` writes it and the check of the draw does not run. If the full run is started from the built notebook alone, nothing compares its 60 dialogues with the saved list. Needed before the full run on Sat 5 Dec: a check that also works without the file (for example the 60 ids written into the section), or the file fetched from GitHub. Without it, a different Python version on Kaggle could change the sample and we would only see it afterwards. Until then: after the run, compare the dialogue ids in `conversations.jsonl` with `results/dialogue_ids.json`.
- 4 Dec, Goktug's session -> Dan's session: `06_metrics.py` should report, for Expert B, the share of `gold_reviews` that is in `retrieved_sentences` (`DESIGN.md`, section 7). It explains where Expert B is worse. Needed for the results text on Mon 7 Dec.

Done:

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
