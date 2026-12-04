# Conversational AI (VU, XB_0119), Group 7

Group: Antonia Bulai, Danila Popusoi, Goktug Yildirim.

This repo is for the **final project**. It started as the place for our paper presentation (13 Nov 2026). Those files are still here, in `presentation/`.

## The final project

We build a tutorial-style notebook with two LLM agents that talk to each other.

A user asks something about a hotel or a restaurant. The dialogues come from the DSTC11 Track 5 data, the same data as in the course notebooks.
The Beginner agent passes the request on and asks questions. The Expert agent has the customer reviews and answers from them.
At the end they produce one reply that could be sent back to the user.

We run at least 50 of these conversations with two different versions of the Expert and compare them:

- with things we can count (number of turns, number of tokens),
- with an LLM that judges the final reply,
- with our own ratings on a small set, to see if the LLM judge agrees with us.

## Dates

| When | What |
| --- | --- |
| **Wed 9 Dec 2026, 23:59** | **Final project notebook** (one .ipynb) on Canvas. Minus 10% per day late |
| Thu 10 or Fri 11 Dec | Oral defence of the project with the teachers |
| Mon 14 Dec, 15:30 | Exam |

The regular TA office hours were cancelled (Canvas). Questions go to Canvas Discussions, or an office hour on request.

## Start here

| If you want to know | Read |
| --- | --- |
| What the full run showed, and what is left before the hand-in, in plain words | [`coordination/WHERE-WE-STAND.md`](coordination/WHERE-WE-STAND.md) |
| The whole project as pictures: what we build, one conversation, the plan day by day | [`coordination/MAP.md`](coordination/MAP.md) |
| Where we are right now and what is next | `coordination/STATUS.md` |
| Who does what, and by when | `WORKSPLIT.md` |
| What the assignment asks, the rubric, what we measured in the data | `docs/project-brief.md` |
| What we decided and why | `DESIGN.md` |
| Which course page is behind each choice | `docs/evidence.md` |
| What the test runs showed | `results/pilot/` |
| How the notebook is put together and who owns which section | `notebook/README.md` |

## Where things are

| Path | What is in it |
| --- | --- |
| `notebook/sections/` | The notebook, one file per section. `notebook/build_notebook.py` joins them into one .ipynb |
| `pilot/` | The two test runs. `pilot.py` is the first one, `pilot_v2.py` the second with the fixed prompts |
| `results/` | Saved conversations and scores. `results/pilot/` has the test runs and what we learned from them |
| `docs/` | The brief, the evidence table, notes on the readings, the questions for the TAs |
| `research/` | Small scripts we used to look at the data, and their output |
| `coordination/` | Working notes between us and the Claude sessions: status, log, AI use |
| `course/` | Lecture slides, papers, Canvas notes and the weekly notebooks |
| `presentation/` | Our paper presentation from 13 Nov. `presentation/tools/keyboard_check.py` checks a file for characters that are not on a normal keyboard |

## How to run

The data (once, it goes into the ignored `data/` folder):

    git clone https://github.com/lkra/dstc11-track5.git data/dstc11-track5

Build the notebook from its sections:

    python notebook/build_notebook.py notebook/sections notebook/final.ipynb

Run it on Kaggle: File -> Import notebook, then Settings -> Accelerator -> GPU T4 x2, internet on, Run All. The account has to be phone verified. Download the result files from the Output tab. A PDF print cuts the output.

Test the conversation loop without a GPU (canned replies in place of the model):

    python pilot/test_loop.py data/dstc11-track5/data

## Working together

- `main` holds the agreed state. Pull before you start: `git pull`
- One branch per work package (`wp-d-agents`, `wp-g-judge`, ...), then a pull request into `main`.
- Commit small. The subject is the work package letter and the result as a plain sentence. Notes for the other people or Claude sessions go in the body of the commit message, see `CLAUDE.md`.
- When you stop, write where you are in `coordination/STATUS.md`.
- Never commit API keys or `.env` files. The dataset and model files do not go in here.
