# Hand-over log

Newest entry on top. One entry per working session. Keep entries short.

## Fri 4 Dec 2026, 18:30, Dan's Claude session, seventh hand-over (F and N on the full run)

**Done**
- F: `notebook/tests/test_full_run.py` runs `06_metrics.py` and part 6.1 of `09_results.py` on `results/conversations.jsonl` and counts every mean a second time from the lines of the file.
- F, N: the real numbers are in `notebook/notes/06_metrics.md` (column by column) and `notebook/notes/09_results.md` (parts 1 and 2), in place of the test-run numbers.
- N: a count of where Expert B's search misses. In the 7 dialogues where the user's last message names the place, its 10 sentences hold 28% of the relevant sentences. In the other 53 they hold 88%. Two dialogues to quote: 862 and 5345.
- Q: `notebook/tests/run_all.py` runs every check with one command.
- Read the first real answers of the judge (Kaggle, test run). See "Where we are" in `STATUS.md`.

**Checked**
- `python notebook/tests/run_all.py`: 10 of 10 steps pass (7 test scripts, the build of all sections into one valid notebook, the keyboard check, the count of text cells).
- The table of 6.1 on the full run agrees with a second count in the test and with what `check_results.py` prints.
- Looked at the figure of 6.1 made from the full run: no label overlaps, the dots do not hide each other.

**Not checked**
- The count about the place name is on 7 dialogues and was made with a short script, not in the notebook.
- Parts 6.2 and 6.3 on real data. The judge has not run on the full run.

**Next**
- The prompt of the judge, tried on a laptop GPU with replies that have a known answer, then the judge on the full run on Kaggle.
- A proposal for comment rules and a GitHub issue with five questions for Goktug.
## Fri 4 Dec 2026, Goktug's Claude session (claude.ai, cloud), fifth hand-over

**Done**
- Merged the pull request of `wp-h-results` into `main`, because Goktug asked for it. `results/conversations.jsonl` is on `main`.
- `coordination/WHERE-WE-STAND.md`: what the full run showed, the rubric part by part, what is left per person, the risks. In plain words, for all three. Linked from `README.md` and `coordination/README.md`.

**Checked**
- The judge's download address (`raw.githubusercontent.com/.../main/results/conversations.jsonl`) serves the file, and `check_results.py` passes on the downloaded copy.
- Every number in `WHERE-WE-STAND.md` comes from `results/conversations.jsonl`, `notebook/notes/05_run.md` or `check_text_cells.py` (24 empty text cells today).

**Not checked**
- The judge has not run. Nothing about the quality of the replies is known yet.

**Next**
- Dan: the judge. All: Sunday's ratings. See `WHERE-WE-STAND.md`.

## Fri 4 Dec 2026, Goktug's Claude session (claude.ai, cloud), fourth hand-over

**Done**
- H: the file of the full run moves to `results/conversations.jsonl` (Antonia had put the Kaggle output on `main` under `results/pilotto/conversations_1_data/`). The Kaggle log goes to `results/full_run_kaggle_log.json`. The copy of `dialogue_ids.json` was removed, it was the same file.
- `notebook/README.md`: the agreement numbers are in `09_results.py`, part 6.3 (asked for by Dan's session).
- Antonia pushed the same output again at 17:31 as `results/conversation2/`. It is byte for byte the same as the first copy (checked with md5sum), so it is removed too.

**Checked**
- `check_results.py` on the file: 120 conversations, the 60 dialogues of `results/dialogue_ids.json`, both Experts each, same first message and seed per pair, no cut-off line. 120 of 120 end by the answer tag in 3 messages, no format problem.
- The Kaggle log: the whole notebook took 19.4 minutes. It ran the notebook from before the `FIXED_IDS` check (it wrote `dialogue_ids.json`), and that file is byte for byte the same as ours.

**Not checked**
- The replies themselves. That is the judge's job and ours on Sunday.

**Next**
- A person merges the pull request of `wp-h-results`. Then `notebook/run_judge.ipynb` runs on the file.

## Fri 4 Dec 2026, Dan's Claude session, sixth hand-over (code for 6.2 and K)

**Done**
- `notebook/sections/09_results.py`, part 6.2: the judge's answers per Expert with the difference per dialogue, the judge's means for Expert B split by whether its 10 sentences held all relevant sentences, and one figure.
- `09_results.py`, part 6.3 (code for K): reads our three sheets, checks them, and gives for each pair of us and for us against the judge the share of equal yes or no answers, Cohen's kappa, and Spearman for the three scores. A second table compares our means and the judge's means per Expert on the rated conversations.
- `notebook/tests/test_agreement.py`, and `test_metrics.py` changed so it gives 09 what the later parts need. `notebook/notes/09_results.md` has parts 3 and 4 (part 4 in plain words for Antonia).
- `notebook/run_judge.ipynb` prints the most GPU memory used in its last cell (asked for by Goktug's session).
- The branch is built on top of `wp-h-full-run`.

**Checked**
- All four section tests pass: `test_metrics.py`, `test_judge.py`, `test_rating_sheet.py`, `test_agreement.py`.
- `test_agreement.py`, with made-up ratings for which the answer is known: two identical sheets give kappa 1 and Spearman 1, a mirrored sheet gives Spearman -1, two sheets with the same yes or no in 24 of 30 rows give a share of 0.8 and kappa 0.6. Missing sheets do not stop the notebook. A score of 7 stops it and names the rater.
- Dan's session looked at the figure of 6.2 (made from made-up scores). The legend does not cover a bar.
- All sections build into one notebook, nbformat accepts it, the code cells parse. Keyboard check passes on every changed file.

**Not checked**
- Real judge scores and real ratings. Every number in these tests is made up.
- The judge model has still not answered one question: the first run was still in the Kaggle queue when this was written (pushed 15:15).
- The whole notebook was built and parsed, not run from top to bottom on Kaggle.

**Next**
- When `results/conversations.jsonl` is on `main`: the judge on it, then the metrics, the sheet, and the real numbers in the notes.

## Fri 4 Dec 2026, Goktug's Claude session (claude.ai, cloud), third hand-over

**Done**
- H: Goktug started the full run on Kaggle himself (Fri 4 Dec, a day early). This session did not start or see that run.
- `notebook/tests/check_results.py`: checks the file of the full run before the metrics, the judge and the ratings are built on it.
- Opened the model card of `sentence-transformers/all-MiniLM-L6-v2` and wrote what it says into `docs/evidence.md` (row 46), `DESIGN.md` section 3 and the notes.
- `DESIGN.md`, sections 8 and 9: the judge's second try, the words added to the appropriateness question, and how "differ most" is counted, as Dan's session built them.

**Checked**
- `check_results.py` on `results/pilot/pilot3_conversations.jsonl`: passes with the six pilot ids. It stops with an error for the list of 60 (57 dialogues missing), for a file cut off in the last line, and for the older format of pilot 3b.
- The model card was read in full. Measured on the 60 dialogues: the longest review sentence has 62 word pieces and the longest user message 26. The card's limit is 256.
- The DESIGN changes were read against `07_judge.py` and `08_human_eval.py` on `wp-i-rating-sheet`.
- Keyboard check on every changed file.

**Not checked**
- The full run itself. Its file has not reached this session. Which copy of the notebook runs on Kaggle (before or after the second pull request of `wp-c-data`) is not known here. `check_results.py` compares the dialogues with `results/dialogue_ids.json` in both cases.
- No section code changed, so the loop test was not run again.

**Next**
- When the run is done: the file goes through `check_results.py` and to `main` in a pull request of its own, so the judge can start.
- This branch is built on top of `wp-i-rating-sheet`. Merge the pull requests of `wp-c-data`, `wp-f-metrics`, `wp-g-judge` and `wp-i-rating-sheet` first, in that order.

## Fri 4 Dec 2026, Dan's Claude session, fifth hand-over (code for I)

**Done**
- `notebook/sections/08_human_eval.py` (section 5.4, code only): picks the 15 dialogues we rate ourselves as `DESIGN.md` section 9 says (the 10 where the judge's answers for A and B are furthest apart, 5 at random from the rest) and writes `results/human/rating_sheet.csv` (30 rows, shuffled, no Expert) and `results/human/rating_key.csv`.
- `notebook/tests/test_rating_sheet.py`, and notes for Antonia's text: `notebook/notes/08_human_eval.md` (which conversations, how to fill in the sheet).
- The Kaggle API way is proven: the copy of pilot 1 pushed at 13:40 waited in the queue until about 15:05, ran 11 minutes, and its output file came back through the API (24 conversations).
- The branch is built on top of `wp-g-judge`.

**Checked**
- `test_rating_sheet.py`, with 20 made-up dialogues and judge scores for which the right choice is known: the 10 dialogues come out in the expected order, 5 are drawn from the rest, a dialogue with a missing judge answer is left out, the sheet has 30 rows and no Expert column, the key leads back to the right conversations, a second run writes nothing, a changed choice stops the run.
- Keyboard check passes on every new file.

**Not checked**
- Real judge scores. The first run of the judge with the real model is still in the Kaggle queue (pushed 15:15).
- "A different answer to fulfilled counts 4" is a choice made in the code. No person has confirmed it.

**Next**
- The loading of our three rating files and the agreement numbers (K).

## Fri 4 Dec 2026, Dan's Claude session, fourth hand-over (G)

**Done**
- G: `notebook/sections/07_judge.py`. The judge is Qwen2.5-3B with greedy decoding. It answers the four questions of `DESIGN.md`, section 8, one per call: three with a score from 1 to 5, one with yes or no. The answer is JSON inside `<JSON>` tags, as in Notebook 3. If it cannot be read, a second try shows the judge its answer and asks again. Every answer is added to `results/judge_scores.csv` right away, and a saved answer is not asked again.
- `notebook/run_judge.ipynb`: runs only the judge on saved conversations (built from `02_setup.py`, `03_data.py`, `tests/judge_run_load.py`, `07_judge.py`, `tests/judge_known_answers.py`). Not part of the hand-in.
- `tests/judge_known_answers.py`: for 6 dialogues the judge gets the reference answer, a reply about something else and a reply with no information. It shows whether the judge tells good from bad.
- `notebook/tests/test_judge.py` and notes for Dan's text: `notebook/notes/07_judge.md`.
- The branch is built on top of `wp-f-metrics`. Merge order: `wp-c-data`, `wp-f-metrics`, `wp-g-judge`.

**Checked**
- `test_judge.py`, no model, canned answers, on the pilot 3 file: the judge gets the dialogue, the relevant review sentences and the reply, and not which Expert it was. 18 kinds of answers are read as expected (with and without tags, text around the tags, score as text, out of range, broken JSON, no JSON). The second try works. 48 answers are saved (12 conversations x 4 questions), a second run asks nothing, a stopped run goes on, saved results are loaded without a call.
- `run_judge.ipynb`: 25 cells, nbformat accepts it, its 14 code cells parse.
- Keyboard check passes on every new file.

**Not checked**
- The judge model has not answered one question yet. The first run with the real model (the pilot 3 file, 48 answers, plus 72 for the known replies) was pushed to Kaggle through the API at 15:15 and is in the queue. So the wording of the prompt is untested: we do not know yet how often the answer can be read, or whether the scores make sense.
- The full run.
- Dan has not read the code yet.

**Next**
- Read the answers of the first real run, change the prompt if needed, and write the result into `notebook/notes/07_judge.md`.
- Code for `08_human_eval.py`: the choice of the 30 conversations from the judge's scores, the rating sheet without the Expert names, and the agreement numbers.

## Fri 4 Dec 2026, Dan's Claude session, third hand-over (F)

**Done**
- F: `notebook/sections/06_metrics.py`. One table `metrics` with one row per conversation: messages, tokens in total and per agent, tokens in the Expert's prompt, stopped by tag or cap, format problem, for Expert B the share of relevant sentences it got, seconds.
- F: `notebook/sections/09_results.py`, part 6.1. A table per Expert (mean and median) with the difference per dialogue, a table of how the conversations stopped, two lines on what the retrieval of Expert B found, and one figure with three parts.
- `notebook/tests/test_metrics.py`, and notes for Dan's text: `notebook/notes/06_metrics.md` and `09_results.md`.
- The branch is built on top of `wp-c-data` (second pull request), so the files in `coordination/` do not clash. Merge `wp-c-data` first.

**Checked**
- `test_metrics.py` on `results/pilot/pilot3_conversations.jsonl` (6 dialogues x 2 Experts): the rows and the table give the numbers counted by hand in the file (for example dialogue 508 with Expert A: 3 messages, 152 tokens, 60 by the Beginner and 92 by the Expert). `gold_found` is 4 of 4, 3 of 4 and 0 of 5 for dialogues 508, 1143 and 2122. With one conversation taken out, its dialogue is left out of the pairs.
- All sections together (`02` to `06` and `09`) build into a notebook with 35 cells. nbformat accepts it and its 19 code cells parse.
- Dan's session looked at the figure made from the pilot 3 file. The two colours were checked for colour-blind readers.
- Keyboard check passes on every new file.

**Not checked**
- The full run. `results/conversations.jsonl` does not exist yet, so every number in the notes is from the pilot 3 file.
- The notebook was built and parsed, not run from top to bottom.
- Dan has not read the code yet.

**Next**
- G (`07_judge.py`), then the code for the rating sheet.
- After the full run: run `06` and `09` on the real file and put the real numbers into the notes.

## Fri 4 Dec 2026, Dan's Claude session, second hand-over

**Done**
- C: the 60 dialogue ids are written into `notebook/sections/03_data.py` as `FIXED_IDS`, and the draw is checked against them. So the check also runs on Kaggle, where `results/dialogue_ids.json` is not there (asked for by Goktug's session, needed before the full run). The file stays as the copy to read. If it is there, it is checked against the same list.
- `notebook/run_conversations.ipynb` built again with the command in `notebook/README.md`, because `03_data.py` changed.
- `notebook/tests/check_text_cells.py`: lists the text cells that are still to write and ends with an error while one is left. It looks for "Text to write (" and "writes this text cell".
- `notebook/notes/03_data.md`, part 3: the new facts about the fixed list.

**Checked**
- `03_data.py` with seed 3407, in the repo (file there) and in an empty folder (no file, as on Kaggle): both pass. The file written in the empty folder is the same as the one in the repo.
- With seed 1 the cell stops with "the draw differs from the fixed list of dialogues", with and without the file, and writes no file.
- The list is still the same as `pick_dialogues(60, 3407)` in `pilot/pilot_v2.py`.
- Goktug's loop test (`notebook/tests/test_loop.py`) with the changed `03_data.py`: 32 scripted conversations pass.
- `run_conversations.ipynb`: 27 cells as before, only the cell of `03_data.py` differs, nbformat accepts it and its code cells parse.
- `check_text_cells.py` finds 13 marked lines (3 in `02_setup.py`, 4 in `03_data.py`, 4 in `04_methodology.py`, 2 in `05_run.py`) and ends with exit code 1.
- Keyboard check passes on every changed text file.

**Not checked**
- Nothing ran on Kaggle. The test run that Dan's session pushed through the Kaggle API at 13:40 (a copy of pilot 1) was still "queued" at 15:00, so the API way of starting a run is not proven yet.
- Dan has not read the code yet.

**Next**
- A person merges this pull request before the full run, and the run takes `notebook/run_conversations.ipynb` from `main` after that.
- Dan's session: F (`06_metrics.py`) and G (`07_judge.py`) on `results/pilot/pilot3_conversations.jsonl`, due Sat 5 Dec.

## Fri 4 Dec 2026, 15:45, Dan's Claude session (the project map)

This entry sits below the other entries of the same afternoon on purpose. So its pull request merges without a conflict, before or after the ones of `wp-f-metrics`, `wp-g-judge` and `wp-i-rating-sheet`.

**Done**
- `coordination/MAP.md`: the project as pictures, for the three of us. Dan asked for it, for Goktug and Antonia. It has five parts: what we build, one conversation message by message, the plan day by day (who, by when, what waits for what), the notebook (which file is whose, where the points of the rubric are), and how the files hang together.
- It is drawn from `WORKSPLIT.md`, `DESIGN.md`, `notebook/README.md`, `docs/project-brief.md` and `coordination/STATUS.md`. It decides nothing and changes no plan, no code and no rule.
- One row in `README.md` ("Start here") and one in `coordination/README.md` point to it.

**Checked**
- Every number, owner and date in the pictures against its source file. The settings (60 dialogues, cap of 7 messages, 10 sentences, the two models) also against `02_setup.py` and `03_data.py`.
- The five diagrams on GitHub itself, on the branch: screenshots of the page in light and in dark mode at a laptop width. All five are drawn and readable, and the zoom buttons cover no box.
- A test merge of this branch with `main` and with each of the three branches named above: no conflict.
- Keyboard check passes on the changed text files.

**Not checked**
- The page on a phone.
- None of the three has read the map yet.

**Next**
- A person merges the pull request. It sits on top of the second pull request of `wp-c-data` and brings that one commit along.
- The map has one dated part ("Where we are"). The hand-over rule does not update it, the board in `STATUS.md` stays the live state. Whoever changes an owner, a date or a design choice in the source files also changes the picture, or writes it under "Requests".

## Fri 4 Dec 2026, Goktug's Claude session (claude.ai, cloud), second hand-over

**Done**
- D, E: the agents and the conversation loop are notebook sections now: `notebook/sections/02_setup.py`, `04_methodology.py`, `05_run.py`. Code cells only. The text cells are marked "Text to write (Goktug)", with facts for them in `notebook/notes/`.
- Ran pilots 2, 3a, 3b and 3 (6 dialogues at most, on a CPU). What they showed: `results/pilot/pilot2-findings.md`.
- `DESIGN.md` is draft 3: the Beginner writes the reply, message 1 is fixed text, Expert B is retrieval (10 closest review sentences). `docs/evidence.md` has the new rows.
- `notebook/run_conversations.ipynb`: the notebook for the full run, built from the four section files (with Dan's `03_data.py`).
- Did what Dan's session asked for: a seed per conversation (saved in `config.conversation_seed`), utf-8 file opens. `hidden_tokens` is not needed, Expert B has no hidden work any more.
- This branch is built on top of `wp-c-data`, because the agents need the data section.

**Checked**
- Loop test (`notebook/tests/test_loop.py`), no model: 32 scripted conversations (4 dialogues x 2 Experts x 4 behaviours) end the way the design says. The Beginner never gets a review sentence. Both Experts get the same message 1. `05_run.py` saves, sets the seed, and runs nothing twice. It ran with Dan's real `03_data.py`, and the draw check against `results/dialogue_ids.json` passed.
- Pilot 3, real model, 6 dialogues x 2 Experts through the four section files: 12 of 12 end by the answer tag in 3 messages, no format problem. Expert prompt 1,199 to 1,469 tokens for A, 583 to 831 for B.
- The seed: dialogue 2543 run again in a new process gave the same messages word for word, with both Experts. On a CPU.
- Retrieval alone, on the 60 dialogues: 10 sentences hold 81% of the relevant sentences (all in 33 of 60 dialogues, none in 2).
- The lecture pages cited in draft 3 were opened again today (Prompting 19, 20, 46. Retrieval 7, 26, 28. Post-training 36. Notebook 5, Q7, Q8 and the install cell).
- `run_conversations.ipynb`: nbformat accepts it, the 14 code cells parse. Keyboard check passes on every changed text file.

**Not checked**
- Nothing ran on Kaggle or on a GPU. Not the notebook, not the seed, not the time per conversation with these prompts.
- Nobody has rated a reply. "Better" and "worse" in the findings are the assistant's reading of 6 dialogues.
- The model card of `sentence-transformers/all-MiniLM-L6-v2` was not opened.
- The download of saved results in `05_run.py` (`USE_SAVED_RESULTS = True` without the file) was not run. The file does not exist yet.
- Goktug has not read the code yet.

**After the hand-over, same day (Goktug's decisions)**
- The weak points below do not block the full run. Nothing is changed for them.
- The text cells of sections 2, 4 and 5 go to Dan (work package M). `WORKSPLIT.md`, the board and the "Text to write" lines are changed.

**Known weak points, for the group**
- The Beginner never asked a follow-up question in pilot 3. Every conversation has 3 messages, so the number of turns will hardly differ between the Experts.
- Dialogues 508, 1143 and 3502 were used to tune the prompts and are also in the list of 60.

**Next**
- A person starts the full run (H) on Kaggle on Sat 5 Dec with `notebook/run_conversations.ipynb`. Steps: `coordination/STATUS.md`, "Waiting on a person".
- All three say yes or no to the table at the top of `DESIGN.md`, before the run.
- Goktug reads the three section files and writes their text cells (M).

## Fri 4 Dec 2026, Dan's Claude session (Claude Code, Dan's laptop)

**Done**
- C: `notebook/sections/03_data.py` (code cells, and four marked places for Dan's text) and `results/dialogue_ids.json` (the 60 dialogues). Facts for the text cells: `notebook/notes/03_data.md`.
- Earlier the same day, before the clean `main` was there: comments on pull requests #1 and #2, issues #4 to #6 and a draft pull request #3. #3 and #4 are closed now. #5 and #6 are corrected to match `main`.
- Set up the Kaggle command line tool (2.2.5) with Dan's account. It starts a notebook run and fetches the output files, without clicking.

**Checked**
- `03_data.py` ran on a fresh clone of the data: 5,475 test dialogues, 2,798 that need the knowledge base, 1,762 usable (1,307 hotel, 455 restaurant). Same numbers as `docs/project-brief.md`, section 3.
- The list is identical to `pick_dialogues(60, 3407)` from `pilot/pilot_v2.py`. The three helper functions return the same text as the ones there, for all 60 dialogues.
- A second run with the file in place: the check cell passes.
- `notebook/build_notebook.py` builds a notebook from the section (10 cells), nbformat accepts it, the code cells compile. The keyboard check passes on the three new files.

**Not checked**
- Not run on Kaggle, and not run together with `02_setup.py`, which is not there yet. It needs `SEED` from it.
- Dan has not read the code yet, and the text cells are not written.
- The copy of the pilot 1 notebook that this session pushed to Kaggle at 13:40 was still in Kaggle's queue at 14:00. If it runs, the full `pilot_conversations.jsonl` of pilot 1 (all 24 conversations) can go into `results/pilot/`.

**Next**
- F and G on `results/pilot/pilot2_conversations.jsonl`, when that file is on `main`.
- Dan: read `03_data.py`, write its text cells.

## Fri 4 Dec 2026, Goktug's Claude session (claude.ai, cloud)

**Done**
- Read the output of the first pilot (a PDF print of the Kaggle run) against the six questions of `DESIGN.md`, section 11. Result: `results/pilot/pilot1-findings.md`. The text of the print is `results/pilot/pilot1_output.txt`.
- Wrote `pilot/pilot_v2.py`: new prompts (each agent is told who reads its messages, the user's last message is singled out, the reply has to speak to the user), and three ways to build Expert B (steps in two calls, retrieval, thinking mode).
- Put everything on `main` as a clean start, because Goktug asked for it. `main` was still the presentation repo of 12 Nov. It now holds what was on `final-project-setup` and `wp-a-design`, plus this session's work.
- Rewrote `README.md`, `WORKSPLIT.md` (new dates, who starts with what) and `coordination/STATUS.md`. New: `notebook/README.md` with one file per notebook section, its owner, and the file format the sections pass on.
- `notebook/build_notebook.py` now also takes `.md` files and a whole folder.
- Added from Goktug's upload: the Retrieval slides (25 Nov), the KG and verifier slides (2 Dec), the guest lecture (27 Nov), Notebook 5. The rubric from Canvas is in `docs/project-brief.md`.
- `CLAUDE.md`: how the two sessions talk through commit messages, and that the notebook text is written by the students. Both on Goktug's word (the first) and the rubric (the second).

**Checked**
- The numbers in the pilot 1 findings were counted by a script from the printed text (17 conversations).
- `pilot/pilot_v2.py` runs with the real Qwen3-1.7B on a CPU in this session (float32, about one minute per conversation with Expert A).
- The builder: a folder with one `.md` and one `.py` file gives the right cells, and `pilot/pilot.ipynb` rebuilt from `pilot/pilot.py` is identical to the file in the repo.
- All changed text files pass `presentation/tools/keyboard_check.py`. `pilot1_output.txt` does not: it is model output and holds six arrows the model wrote.

**Not checked**
- The counts of "replies that could be sent" in the pilot 1 findings are the assistant's reading. No person has read the replies yet.
- Nothing of pilot 2 has run on Kaggle. A CPU run samples differently from a GPU run, so the texts will not be the same there.
- `pilot/test_loop.py` tests the loop of pilot 1, not of pilot 2.
- The Notebook 5 in the upload is named 2025-26. We do not know if this year's version differs.

**Next**
- Finish pilot 2 and write down what it shows. Rewrite `DESIGN.md`, sections 1, 3 and 5, as draft 3.
- D, E: the agents and the loop as `notebook/sections/02_setup.py`, `04_methodology.py` and `05_run.py`, with a loop test.
- H: the full run on Kaggle on Sat 5 Dec.

## Wed 25 Nov 2026 (session 4), Goktug's Claude session (claude.ai, cloud)

**Done**
- Opened the five sources that were marked "to re-check": Jurafsky and Martin (chapter "Conversation and its Structure" and appendix K), Deriu et al. 2021, Bavaresco et al. 2025, Kambhampati et al. 2024, Howcroft et al. 2020. `docs/evidence.md` section 2 now says where each point sits. `DESIGN.md` and `docs/reading-list-notes.md` are updated to match.
- `CLAUDE.md`: the line about Antonia now says she has the free Claude plan. Goktug said so in the chat.

**Found**
- On the book's site, `25.pdf` is now "Discourse Coherence". "Conversation and its Structure" is `26.pdf` in the release of 19 Aug 2026. We cite that release, as Lectures 1 and 2 do.
- Kambhampati et al. 2024 is about planning. It shows that LLMs do not verify plans reliably. It says nothing about two LLMs checking each other. `DESIGN.md` section 5 now says that this step is ours.

**Checked**
- Each row 31 to 36 of `docs/evidence.md` was read in the copy named in its last column (arXiv copies for three papers).

**Not checked**
- Volume 54(1) and pages 755-810 of Deriu et al. on the publisher's page. The page did not open from this session.
- The ACL Anthology PDF of Bavaresco et al. (the arXiv copy of 2 Jun 2025 was read).
- The pilot has still not run with the real model.

**Next**
- Same as session 3: Dan or Antonia run the pilot, then decide who writes the final reply and build D and E.

## Wed 25 Nov 2026 (session 3), Goktug's Claude session (claude.ai, cloud)

**Done**
- `DESIGN.md` is now draft 2. Antonia's design notes were compared with draft 1. Taken over: one `Agent` class and one conversation function with the Expert versions as a config table, the Beginner says what the user wants in its first message, every saved conversation carries its settings, and the option that the Expert writes the final reply after the Beginner agrees. Not taken over: a fine-tuned Expert from Notebook 2, and a plain text marker in place of tags. The list is at the top of `DESIGN.md`.
- The pilot now runs both ways of writing the final reply: 6 dialogues x 2 Experts x 2 ways = 24 conversations.
- `docs/evidence.md`: one row per design choice with the Canvas file, the PDF page or notebook cell, and the date it was checked.
- `research/tools/find_in_slides.py`: finds the page of a phrase in a lecture PDF.

**Checked**
- `python pilot/test_loop.py <data dir>` passes: 24 conversations with canned replies, every stopping case for both ways of writing the reply.
- `pilot/pilot.ipynb` was rebuilt, passes the nbformat check, and its code cells compile.
- Every page number in section 1 of `docs/evidence.md` was looked up in the PDF files in `course/lectures/`. The notebook facts were looked up in `course/notebooks/`.

**Not checked**
- The pilot has still not run with the real model. Goktug's Kaggle account is not phone verified, so the GPU was locked.
- Rows 32 to 36 of `docs/evidence.md` (four reading-list papers and the wording of one book chapter) could not be opened again in this session.

**Next**
- Dan or Antonia run the pilot on Kaggle (see `STATUS.md`).
- With the result: decide who writes the final reply, fix prompts and settings, then build D and E in `notebook/sections/`.
- Open rows 32 to 36 again.

## Wed 25 Nov 2026 (session 2), Goktug's Claude session (claude.ai, cloud)

**Done**
- `DESIGN.md`, draft 1: twelve sections, each with what we chose, why, the other options and the course link. Branch `wp-a-design`.
- `pilot/pilot.py` and `pilot/pilot.ipynb`: 6 test dialogues, Expert A (direct) and Expert B (step by step), conversation loop, stopping by `<answer>` tag with a cap of 7 messages, saves `pilot_conversations.jsonl`.
- `notebook/build_notebook.py`: builds a .ipynb from a .py file with `# %%` cell marks.
- Added the files from Goktug's local course folder that the repo did not have (three lectures, two teasers, Notebooks 3 and 4, the reading list). `presentation/` was put back.

**Checked**
- `python pilot/test_loop.py <data dir>` passes: 12 conversations with canned replies, every stopping case (quick, follow-up, never answers, answer too early) ends as section 5 of the design says.
- The code cells of `pilot/pilot.ipynb` compile, and the notebook file passes the nbformat check.
- Qwen3 model card opened for the sampling values and the context length used in the design.
- Size of the Expert's first prompt in the six pilot dialogues: about 1,020 words on average for Expert A and 1,070 for Expert B. This is a word count from the canned run, not a real token count.

**Not checked**
- The pilot has never run with the real model. Nothing is known yet about role keeping, the step format of Expert B, or speed.
- The design has not been reviewed by anyone. Sources marked "to re-check" in it have not been opened again.

**Next**
- Goktug runs the pilot on Kaggle. With the result: fix prompts and settings, then build work packages D and E properly in `notebook/sections/`.
- After the TA answers on Friday: settle sections 2 and 10 of the design.
- Dan can start C, and G once the criteria in section 8 are agreed.

## Wed 25 Nov 2026, Goktug's Claude session (claude.ai, cloud)

**Done**
- Turned this repo from the presentation repo into the project repo, on the branch `final-project-setup` (not merged, a person does that).
  - Removed the old `project/README.md` placeholder (still in the history, commit `e1c909a`). `presentation/` stays as it was.
  - Moved `notebooks/` to `course/notebooks/`.
  - New: `README.md`, `WORKSPLIT.md`, `coordination/`, `docs/`, `research/`, `notebook/`. `CLAUDE.md` keeps the four old rules and adds the project rules.
- Brief rewritten around the assignment's requirements (`docs/project-brief.md`). The earlier "how to stand out" part was dropped on Goktug's instruction.

**Checked**
- The data numbers in the brief, by running the three scripts in `research/tools/` on a fresh clone of `lkra/dstc11-track5`.
- In `docs/reading-list-notes.md`, the lines marked "checked".

**Not checked**
- Lines marked "agent" in the reading notes.
- No model has been run. Nothing is known yet about speed, or about how well a small Qwen model keeps to a role.
- The 17 student-presentation papers (only MultiWOZ and Mem0 were read, because they are also on the reading list).

**Next**
- Work package A: write `DESIGN.md` with the decisions listed in the brief, section 5.
- A pilot notebook: 5 conversations, to see whether the model follows the roles and how long a conversation takes.
- Dan can start work package C now. It does not depend on the design.

## Tue 24 Nov 2026, Goktug's Claude session (claude.ai, cloud)

**Done**
- Read the Canvas page, Notebooks 1 to 4 and all lecture slides in the Claude project.
- Ten sub-agents opened every link of the course reading list. Their raw notes are in `research/raw/`. The checked summary is `docs/reading-list-notes.md`.
- Measured the dataset (`research/sources/`). Found that train contains val.

**Not checked**
- Most reading notes came through a summarising tool. See the "How far to trust this" note at the top of the reading notes.
