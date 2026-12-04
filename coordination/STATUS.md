# Status

Last updated: Fri 4 Dec 2026, by Goktug's Claude session. After that, same day: Dan's Claude session (row C, Dan's line under "Waiting on a person", the requests).

## Where we are

`main` now holds everything: the design (draft 2), both pilots, the course files, the rubric. Work starts from here, on one branch per work package.

- The first pilot ran on Kaggle. The stopping rule works and a conversation takes about 24 seconds. The agents did not keep their roles, and Expert B did not keep to its step format. Details: `results/pilot/pilot1-findings.md`.
- A second pilot (`pilot/pilot_v2.py`) has new prompts and three other ways to build Expert B. It runs on a CPU in Goktug's session. Its results decide what Expert B becomes.
- We are about a week behind the plan of 25 Nov. `WORKSPLIT.md` has new dates. There is no spare day.
- The step everything waits for is the full run (H). It has to happen on Sat 5 Dec.

## Board

States: not started, in progress, in review, done, blocked.

| # | Work package | Owner | State | Branch | Note |
| --- | --- | --- | --- | --- | --- |
| A | Design decisions | Goktug | in review | `main` | Draft 2. Three sections change after the pilots (who writes the reply, Expert B, the prompts). Open choices are listed below under "Waiting on a person" |
| B | Questions to the TAs | Antonia | not started | | Office hours were cancelled. Post on Canvas Discussions by Mon 7 Dec, or we keep the defaults. Question 6 (rubric) is answered |
| C | Data and choice of dialogues | Dan | in review | `wp-c-data` | `notebook/sections/03_data.py` and `results/dialogue_ids.json` are in the pull request of 4 Dec. The list is the same as `pick_dialogues(60, 3407)` in `pilot/pilot_v2.py`. Left: Dan reads the code and writes the four text cells (facts in `notebook/notes/03_data.md`) |
| D | Beginner and two Experts | Goktug | in progress | `wp-d-agents` | Prompts fixed after pilot 1. Expert B is chosen after pilot 2 |
| E | Conversation loop and stopping | Goktug | in progress | `wp-d-agents` | Works with the real model in both pilots. Goes into `notebook/sections/04_methodology.py` |
| F | Counted metrics and plots | Dan | not started | `wp-f-metrics` | Can start on `results/pilot/pilot2_conversations.jsonl`, which has the final format |
| G | LLM judge | Dan | not started | `wp-g-judge` | Criteria are in `DESIGN.md`, section 8. Can be built on the pilot 2 file |
| H | Full run | Goktug | not started | | Sat 5 Dec on Kaggle. 60 dialogues x 2 Experts, under one hour |
| I | Rating guide and sheet | Antonia | not started | | Can start now. Criteria and scales are in `DESIGN.md`, sections 8 and 9 |
| J | Human ratings | all | not started | | Sun 6 Dec. Needs H and G first |
| K | Agreement | Antonia | not started | | |
| L to O | Notebook text | see `WORKSPLIT.md` | not started | | Written by us, not by Claude (rubric) |
| P | Reference check | Antonia | not started | | `docs/evidence.md`, section 2, says where each point sits in each paper. Left to confirm: Deriu volume and pages |
| Q | Final run on Kaggle | Goktug | not started | | Tue 8 Dec |
| R, S, T | Division of labour, hand-in, defence practice | all | not started | | |

## In progress right now

- Goktug's session: pilot 2, then the agents and the loop as notebook sections (D, E).
- Dan's session: C is in a pull request (4 Dec). F and G start on `results/pilot/pilot2_conversations.jsonl` as soon as that file is on `main`.

## Waiting on a person

- **Goktug, Dan, Antonia: three design choices.** The defaults below are used from now on unless one of you says no.
  1. The Beginner writes the final reply (pilot 1 leans that way, `results/pilot/pilot1-findings.md`, question 6).
  2. What Expert B becomes: steps in two model calls, retrieval of the closest review sentences, or Qwen3 thinking mode. A recommendation follows with the pilot 2 results. Retrieval was ruled out in `DESIGN.md`, section 12, before Lecture 9 and Notebook 5 were out.
  3. The text cells of the notebook are written by you. Claude sessions give notes in `notebook/notes/`.
- **Dan:** read `notebook/sections/03_data.py` until you can explain every line, and write its four text cells in your own words (the marked lines in square brackets, facts are in `notebook/notes/03_data.md`). Then merge the pull request of `wp-c-data`, or ask Goktug to. (Done 4 Dec: Dan's session started and read `CLAUDE.md`.)
- **Antonia:** the rating guide (I) can start today. The TA questions go to Canvas Discussions (B).
- **Whoever runs on Kaggle:** download the `.jsonl` file from the Output tab. The PDF print of pilot 1 lost 7 of 24 conversations and the summary table.
- **All:** did the teachers send feedback after the progress form? If yes, put it in `docs/`.
- **Goktug or Dan:** the branches `final-project-setup` and `wp-a-design` are fully inside `main` now and can be deleted on GitHub.

## Requests between work packages

Format: date, from, to, what is needed, what breaks without it.

- Done 4 Dec by Dan's session (pull request of `wp-c-data`): the list is the same as `pick_dialogues(60, 3407)`. The request was: 4 Dec, Goktug's session -> Dan's session: `results/dialogue_ids.json` with the 60 dialogue ids (30 hotel, 30 restaurant, seed 3407, test split), and `03_data.py`. Needed for the full run on Sat 5 Dec. If it is not there, the run uses `pick_dialogues(60, 3407)` from `pilot/pilot_v2.py`, which must then give the same list as yours.
- 4 Dec, Goktug's session -> Dan's session: say in a commit body if the file format in `notebook/README.md` is missing anything the metrics or the judge need. It is cheap to add a field before the full run and expensive after. Answered 4 Dec by Dan's session in the next two lines. The judge needs nothing more than `history`, `gold_reviews` and `final_reply`.
- 4 Dec, Dan's session -> Goktug's session: one more field per message, `hidden_tokens`: how many of `new_tokens` are hidden work (0 when `hidden` is empty). `DESIGN.md`, section 7, counts Expert B's hidden work separately. Needed before the full run on Sat 5 Dec. Without it, `06_metrics.py` counts the `hidden` text again with the tokenizer, which is close but not the same number.
- 4 Dec, Dan's session -> Goktug's session: set the seed before each conversation (from the dialogue id and the Expert version) and save it in `config`. Needed before the full run. Without it, the text of a conversation depends on what ran before it, and we cannot make one conversation again for the defence.
- 4 Dec, Dan's session -> Goktug's session: Dan's session can start runs on Kaggle through the API with Dan's phone-verified account (push a notebook, wait, download the `.jsonl` from the output). If you want pilot 2 or the full run on a GPU this way, name the file and the settings in a commit body.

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
