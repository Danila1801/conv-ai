# Status

Last updated: Fri 4 Dec 2026, by Dan's Claude session. Before that: Wed 25 Nov 2026 (session 4 of the day), by Goktug's Claude session.

## Where we are

The assignment and all course material have been read. The data has been measured.
Draft 2 of the design is in `DESIGN.md` and waits for the group. `docs/evidence.md` says which course file and page each choice rests on. The pilot notebook is written and waits to be run on Kaggle.

**Fri 4 Dec, from Dan's side.** Nothing moved between 25 Nov and 4 Dec: pull requests #1 and #2 were not merged and the pilot never ran. From 4 Dec Dan's Claude session works on the branch `wp-cfg-evaluation` (on top of `wp-a-design`) and starts every model run on Kaggle through the API, so no run waits for a person. The pilot was pushed to Kaggle on 4 Dec at 13:40. There are no TA answers, so the defaults in `docs/ta-questions.md` apply. The deadline is Wed 9 Dec 23:59. The dates in `WORKSPLIT.md` have passed, the new ones are under "New dates" below.

## Board

States: not started, in progress, in review, done, blocked.

| # | Work package | Owner | State | Branch | Note |
| --- | --- | --- | --- | --- | --- |
| A | Design decisions | Goktug | in review | `wp-a-design` | Draft 2 is in `DESIGN.md`, with Antonia's notes worked in. Everyone: read it and comment in the pull request. Two choices wait for the TAs, one waits for the pilot |
| B | Questions to the TAs | Antonia | not started | | Questions are in `docs/ta-questions.md`. Office hour Fri 27 Nov 13:00, NU-2B17 |
| C | Data and choice of dialogues | Dan | not started | `wp-cfg-evaluation` | Starts Fri 4 Dec evening. `DESIGN.md` section 6 says which dialogues, section 10 has the JSON format. Reuses `pick_dialogues` and the helpers in `pilot/pilot.py` |
| D | Beginner and two Experts | Goktug | in progress | `wp-a-design` | Prompts are in `pilot/pilot.py`. Not run on a GPU yet |
| E | Conversation loop and stopping | Goktug | in progress | `wp-a-design` | Loop and stopping are in `pilot/pilot.py`, for both ways of writing the final reply. Tested with canned replies (`pilot/test_loop.py`), not with the model |
| F | Counted metrics and plots | Dan | not started | `wp-cfg-evaluation` | Starts Fri 4 Dec evening. It no longer waits for E: it is built on the JSON format in `DESIGN.md` section 10, with the output of the fake model in `pilot/pilot.py` |
| G | LLM judge | Dan | not started | `wp-cfg-evaluation` | Starts Fri 4 Dec evening, on the four criteria of `DESIGN.md` section 8 as they stand in draft 2 |
| H | Full run | Goktug | not started | | Waits for D, E |
| I | Rating guide and sheet | Antonia | not started | | Can start once the criteria are fixed in A |
| J | Human ratings | all | not started | | Thu 3 and Fri 4 Dec |
| K | Agreement | Antonia | not started | | |
| L to O | Notebook text | see `WORKSPLIT.md` | not started | | |
| P | Reference check | Antonia | not started | | The list of traps is in `docs/reading-list-notes.md`, section 1. `docs/evidence.md`, section 2, says where each point sits in each paper and what is left to confirm (Deriu volume and pages) |
| Q | Final run on Kaggle | Goktug | not started | | |
| R, S, T | Division of labour, hand-in, defence practice | all | not started | | |

## In progress right now

The pilot runs on Kaggle: `pilot/pilot.ipynb` unchanged, as the private notebook `danilapopusoi/convai-g7-pilot`, version 1, GPU T4 x2, pushed Fri 4 Dec 13:40 by Dan's session. Nobody is editing the pilot files. When it is done, Dan's session puts `pilot_conversations.jsonl` and a findings file in `results/pilot/`.

## New dates (4 Dec, proposal from Dan's side)

| When | What | Who |
| --- | --- | --- |
| Fri 4 Dec evening | Pilot results and findings. C, F, G and the rating code, first on the fake model's output | Dan's session |
| Sat 5 Dec 12:00 | Decision: who writes the final reply | Goktug and Dan |
| Sat 5 Dec | Prompt fixes from the pilot (D, E). Full run of 120 conversations and the judge on Kaggle. Rating sheet out by 19:00 | Goktug's session (D, E), Dan's session (runs, G) |
| Sun 6 Dec, by 18:00 | All three rate the same 30 replies, about 1 hour each | all three |
| Sun 6 Dec evening | Agreement numbers (K), results text (N) | Dan's session, Antonia |
| Mon 7 Dec | Reference check (P), methodology text (M), introduction and conclusions (L, O), division of labour and AI use (R), final run on Kaggle (Q) | as in `WORKSPLIT.md` |
| Tue 8 Dec 20:00 | Freeze: no more changes to code and results. All three have read the notebook | all three |
| Wed 9 Dec 18:00 | Hand in (the deadline is 23:59). Defence practice | all three |

## Waiting on a person

- Goktug: merge pull requests #1 and #2 into `main`. Dan read both on 4 Dec and has no objection. Dan decided not to merge them himself. Until they are merged, Dan's work sits on `wp-cfg-evaluation`, on top of `wp-a-design`.
- Goktug and Dan: decide who writes the final reply (Beginner or Expert), by Sat 5 Dec 12:00. The evidence will be in `results/pilot/FINDINGS.md`. If nobody decides, the rule in `DESIGN.md` section 1 applies.
- All three: rate the same 30 replies on Sun 6 Dec, by 18:00. The sheet comes on Sat 5 Dec.
- Antonia: edit the draft rating guide (comes Sat 5 Dec) and do the reference check with the checklist (comes Sun 6 Dec).
- Old line from 25 Nov, replaced by the first line above: look at the branch `final-project-setup` and merge it into `main`. It removes the old `project/` placeholder and moves `notebooks/` to `course/notebooks/`. `presentation/` stays as it was.
- Done 4 Dec: the account `toni-23-b` has write access to this repo (checked with the GitHub API). The old line was: Dan, check that Antonia has access to this repo.
- Started 4 Dec by Dan's session through the Kaggle API (see "In progress right now"). The old line was: Dan or Antonia, run `pilot/pilot.ipynb` on Kaggle and put `pilot_conversations.jsonl` in `results/pilot/`. The Kaggle account has to be phone verified, otherwise the GPU and the internet switch are locked (that stopped Goktug). Then: Settings -> Accelerator -> GPU T4 x2, internet on, Run All. It is 24 short conversations.
- All: read `DESIGN.md` and say what you would change.
- Antonia or whoever is on campus: the TA questions on Friday.
- All: read `WORKSPLIT.md` and say if the split is fine.

## Requests between work packages

Format: date, from, to, what is needed, what breaks without it.

- 4 Dec, from Dan's session, to Goktug's session: **Runs.** Dan's session starts the pilot, the full run (H) and the final run (Q) on Kaggle through the API, with Dan's phone-verified account. You keep the code and the text of D, E, H and M. Write here what has to run and with which settings. Results land in `results/`. Without it: runs wait for a person again.
- 4 Dec, from Dan's session, to Goktug's session: **Section files.** A proposal for the file names in `notebook/sections/` is in the comment on pull request #2. Please move the prompts, `Agent` and `run_conversation` from `pilot/pilot.py` into your section file, so C, F and G do not import from the pilot. Without it: two copies of the agent code.
- 4 Dec, from Dan's session, to Goktug's session: **One seed per conversation.** `pilot/pilot.py` sets the seed once at the start, so the text of a conversation depends on what ran before it. Proposal: set the seed before each conversation, from the dialogue id and the Expert version. Then one conversation can be made again on its own, and A and B do not depend on the order. Without it: we cannot reproduce a single conversation in the defence.
- 4 Dec, from Dan's session, to Goktug's session: **Assignment text.** Please add the assignment text from Canvas, word for word, to `course/canvas/`. A fresh session will grade the finished notebook against it. Without it: we only check against our own summary in `docs/project-brief.md`.
- 4 Dec, from Dan's session, to Goktug's session: **Saved results on Kaggle.** How does the hand-in notebook find `results/` when `USE_SAVED_RESULTS` is on? Default from our side: `git clone` of this repo, the way the course notebooks clone the data repo. Other option: a Kaggle dataset. Without it: the saved-results switch does not work on Kaggle.
- 4 Dec, from Dan's session, to Antonia: a draft of the rating guide (`docs/rating-guide.md`) and the rating sheet come on Sat 5 Dec. A reference checklist built from `docs/evidence.md` comes on Sun 6 Dec. They are drafts for you to change.
- Closed. (25 Nov: the line about Antonia in `CLAUDE.md` was updated after Goktug said so.)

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
| 4 Dec | Dan | Dan does not merge pull requests #1 and #2. Goktug merges his own work. Dan's work sits on `wp-cfg-evaluation`, on top of `wp-a-design` | Dan's choice. Because the branch is stacked, nobody waits for the merge |
| 4 Dec | Dan | Every run with the real model is started by Dan's session on Kaggle through the API | The pilot waited 9 days for a person to press Run All, and Goktug's Kaggle account is not phone verified. The rule "Kaggle, not a local PC" stays |
| 4 Dec | Dan | C, F and G share one branch and one pull request. Commit subjects still start with the package letter | Four stacked branches cost time and add nothing |
| 4 Dec | Dan | The repo stays public | Dan's choice. For all to know: `course/` with the teachers' slides is public as long as this holds |
