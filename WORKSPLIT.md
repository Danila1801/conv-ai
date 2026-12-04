# Work split

Changed on 4 Dec. The owners are the same as in the proposal of 25 Nov. The dates are new, because we are about a week behind it. If something does not fit, change it here and say so in `coordination/STATUS.md`.

## How we split

- Everyone owns one clear part of the notebook, so in the oral defence each of us can explain our own part without help.
- Goktug and Dan each work with a Claude session. The two sessions do not share a chat. They talk through the commit messages on `main` and through `coordination/`.
- Antonia has the free Claude plan, which is fine for questions but not for long working sessions. So her parts are the ones where a person is needed anyway: the human evaluation, checking the references, and the text that frames the project.
- All three of us rate conversations for the human evaluation. That part cannot be given to one person.
- All three of us read the whole notebook before we hand in.
- Each notebook section is its own file while we work (`notebook/README.md` has the list), so two people never edit the same file. One script joins them into the single .ipynb at the end.
- The text of the notebook is written by us. The rubric gives 0 points for presentation if the content is AI-generated.
- On 4 Dec Goktug gave the text cells of his sections (setup, methodology, running the conversations) to Dan. Goktug keeps the code of these sections and explains it in the defence. Dan now writes the text of sections 2 to 7 and 9.

## Who owns what

| Part | Owner | What it covers |
| --- | --- | --- |
| Agents and conversations | Goktug | The Beginner, the two Expert versions, how they talk, how a conversation stops, saving the conversations |
| Data and automatic evaluation | Dan | Loading the data, picking the dialogues, the counted metrics, the LLM judge, the plots |
| Human evaluation, references and framing | Antonia | Rating guide, organising our ratings, agreement with the judge, checking every reference, introduction and conclusions |

## What starts now (Fri 4 Dec)

Both Claude sessions start at the same time. Nothing below waits for the other side.

| Who | Starts with | Branch | Files | Needs from the other side |
| --- | --- | --- | --- | --- |
| Goktug's session | D, E: the agents and the loop with the prompts from pilot 2. Then H, the full run | `wp-d-agents` | `notebook/sections/02_setup.py`, `04_methodology.py`, `05_run.py` | The list of 60 dialogue ids and `03_data.py` (C). Both are there since 4 Dec (`wp-c-data`) |
| Dan's session | C: the data section and the fixed list of 60 dialogues. Then F, the counted metrics, then G, the judge | `wp-c-data`, `wp-f-metrics`, `wp-g-judge` | `notebook/sections/03_data.py`, `06_metrics.py`, `07_judge.py`, `results/dialogue_ids.json` | Nothing to start. F and G are built on `results/pilot/pilot3_conversations.jsonl`, which has the final file format |
| Antonia | I: the rating guide and the rating sheet. Then the introduction | | `notebook/sections/01_introduction.md`, `docs/rating-guide.md` | The four criteria are in `DESIGN.md`, section 8 |

## Work packages

| # | Work package | Owner | Helps or reviews | Done when | Due |
| --- | --- | --- | --- | --- | --- |
| A | Design decisions (`DESIGN.md`) | Goktug | all read it | Every choice has a reason and a link to course material. All three agree | Fri 4 Dec |
| B | Questions to the TAs (`docs/ta-questions.md`) | Antonia | | Posted on Canvas Discussions, or we go with the defaults written in the file | Mon 7 Dec |
| C | Data loading and choice of dialogues | Dan | Goktug | 60 dialogues from the test split, saved as a fixed list with ids | Fri 4 Dec |
| D | Beginner and two Expert versions | Goktug | Dan | Prompts and settings written and explained | Fri 4 Dec |
| E | Conversation loop, stopping rule, saving to JSON | Goktug | Dan | Every conversation ends by itself or at the cap. The final reply is cut out by code. The loop test passes | Fri 4 Dec |
| F | Counted metrics and plots | Dan | Antonia | Turns, tokens and stop reason per conversation, with one table and one figure | Sat 5 Dec |
| G | LLM judge | Dan | Antonia | Criteria defined in words. Judge gives a score per criterion and "request fulfilled yes or no" for every conversation | Sat 5 Dec |
| H | Full run on Kaggle | Goktug | Dan | 60 dialogues run with both Experts. `results/conversations.jsonl` is in the repo | Sat 5 Dec |
| I | Rating guide and rating sheet | Antonia | Dan | One page that says what each score means, with two examples. A sheet we can fill in without seeing which Expert it was | Sat 5 Dec |
| J | Human ratings | all three | | Each of us has rated the same 30 conversations (about an hour) | Sun 6 Dec |
| K | Agreement between us and with the judge | Antonia | Dan (code) | Numbers and a short text on where we agree and where not | Mon 7 Dec |
| L | Text: introduction | Antonia | Goktug | Written, fits the notebook structure from the assignment | Mon 7 Dec |
| M | Text: setup, methodology and running the conversations (the text cells of `02_setup.py`, `04_methodology.py`, `05_run.py`) | Dan | Goktug (owns the code, explains it), Antonia | Each agent described with its reason and parameter values. Every choice linked to course material. No "Text to write" line left | Mon 7 Dec |
| N | Text: experimental setup and results | Dan | Antonia | Data, stopping, metrics described. Results with figures and tables | Mon 7 Dec |
| O | Text: conclusions (findings, lessons, future work) | Antonia drafts | all | Three paragraphs, as the assignment asks | Tue 8 Dec |
| P | Reference check | Antonia | | Every cited source opened. Authors, year, venue and the claim checked against the source | Tue 8 Dec |
| Q | Final run on Kaggle, top to bottom | Goktug | Dan | "Save & Run All" finishes without errors. Outputs are saved in the file | Tue 8 Dec |
| R | Division of labour paragraph and AI-use statement | all three | | Written together, true to what happened | Tue 8 Dec |
| S | Final read and hand-in | all three | | Each of us has read everything. Uploaded on Canvas | Wed 9 Dec, 23:59 |
| T | Defence practice | all three | | Each of us can answer the questions about our own part, and the basics of the other parts | Wed 9 Dec |

## Timeline

| When | What happens |
| --- | --- |
| Fri 4 Dec | Clean `main`. Second pilot. Agents and loop (D, E), data section (C). Rating guide started (I) |
| Sat 5 Dec | Full run on Kaggle (H). Metrics (F) and judge (G) on the full run. Judge picks the conversations we rate |
| Sun 6 Dec | We rate (J) |
| Mon 7 Dec | Agreement (K). Text for all sections (L, M, N). Plots |
| Tue 8 Dec | Conclusions (O), reference check (P), final run top to bottom (Q), division of labour and AI statement (R) |
| Wed 9 Dec | Final read, hand in before 23:59 (S). Defence practice (T) |
| Thu 10 or Fri 11 Dec | Oral defence |

There is no spare day left. The step that everything else waits for is the full run (H): F, G, J and K all need its file.

## Working in the repo

- One branch per work package, for example `wp-d-agents`. Open a pull request into `main`.
- The subject of a commit is the work package letter and the result as a plain sentence, for example `D: Beginner prompt quotes the dialogue history`.
- Notes for the other session go in the body of the commit message, on lines that start with `To Dan's session:` or `To Goktug's session:`. See `CLAUDE.md`.
- If you stop working, write where you are in `coordination/STATUS.md`. The next person (or their Claude) reads that first.
- Do not commit the dataset, model files or any password or token.
