# notebook/

The notebook we hand in is built from the files in `sections/`. Each file has one owner, so two people (or two Claude sessions) never edit the same file.

    python notebook/build_notebook.py notebook/sections notebook/final.ipynb

The files are joined in the order of their names. A `.md` file is one text cell. A `.py` file has `# %%` in front of a code cell and `# %% [markdown]` in front of a text cell.

## The sections and who owns them

The order follows the structure the assignment asks for.

| File | Section in the assignment | Owner | What is in it |
| --- | --- | --- | --- |
| `00_title.md` | Title | all | Title, group 7, the three names |
| `01_introduction.md` | Introduction | Antonia | What the notebook does and how it is built up |
| `02_setup.py` | Setup | Goktug | Installs, imports, the settings in one place, loading the model, one function that calls the model |
| `03_data.py` | Setup | Dan | Loading DSTC11 Track 5, which dialogues are usable, the fixed list of 60 dialogues, helper functions for reviews and histories |
| `04_methodology.py` | Methodology | Goktug | The prompts, the `Agent` class, the two Experts, the conversation loop, how it stops |
| `05_run.py` | Experimental setup | Goktug | Runs all conversations or loads the saved file. Writes `results/conversations.jsonl` |
| `06_metrics.py` | Experimental setup | Dan | The counted metrics: messages, tokens, how it stopped |
| `07_judge.py` | Experimental setup | Dan | The LLM judge: criteria, prompt, running it. Writes `results/judge_scores.csv` |
| `08_human_eval.py` | Experimental setup | Antonia (text), Dan (code) | Which conversations we rated and why, the rating guide |
| `09_results.py` | Results | Dan | Tables, figures, what we found. Part 6.3: the agreement numbers |
| `10_conclusions.md` | Conclusions | Antonia drafts, all | Findings, lessons learned, future work |
| `11_division_and_ai_use.md` | Division of labor, AI statement | all | One paragraph each |

A file is created by its owner when the work starts. If you need something in a file that is not yours, write it under "Requests" in `coordination/STATUS.md`, or in the body of your commit message.

## Who writes the text

The rubric gives 0 points for presentation if the content is AI-generated, and the code has to be authored by us. So:

- The text cells are written by a person, in their own words. For `02_setup.py`, `04_methodology.py` and `05_run.py` that is Dan (Goktug's decision of 4 Dec). The code of these three files stays Goktug's. Everywhere else the owner of the file writes the text.
- A Claude session may put facts, numbers and pointers to the course material in `notebook/notes/<section>.md`. That folder is working material and is not part of the hand-in.
- Code that a Claude session wrote is read, run and understood by its owner before it goes into the hand-in. What Claude did is logged in `coordination/AI-USAGE.md`.

## What the sections pass to each other

`02_setup.py` gives: the settings (`SEED`, `MODEL_NAME` and so on), `generate(messages, max_new_tokens)` and `set_seed(seed)`.

`03_data.py` gives: `logs`, `labels`, `knowledge_base`, the list `DIALOGUE_IDS`, and the functions `format_history`, `review_sentences`, `gold_review_sentences` and `place_of`. It needs `SEED` from `02_setup.py`.

`05_run.py` gives the file `results/conversations.jsonl`. One line is one conversation:

    {"dialogue_id": 508, "domain": "hotel", "entity_id": "7", "entity_name": "ARCHWAY HOUSE",
     "expert_version": "A", "final_writer": "beginner",
     "config": {"model": "Qwen/Qwen3-1.7B", "seed": 3407, "conversation_seed": 3915, "max_messages": 7, ...},
     "history": [{"speaker": "U", "text": "..."}, {"speaker": "S", "text": "..."}],
     "gold_reviews": ["..."], "reference_response": "...",
     "messages": [{"n": 1, "agent": "beginner", "text": "...",
                   "new_tokens": 0, "seconds": 0.0, "format_ok": true}],
     "retrieved_sentences": null,
     "final_reply": "...", "stop_reason": "answer_tag", "n_messages": 3,
     "n_new_tokens": 161, "seconds": 63.3, "expert_prompt_tokens": 1230}

- `history` is the dialogue with the user. Its last turn is the request.
- `gold_reviews` are the review sentences the dataset marks as relevant. The agents never see them. The judge and the human raters do.
- `retrieved_sentences` is the list of review sentences Expert B got in its prompt. It is `null` for Expert A, which gets all reviews. Comparing it with `gold_reviews` tells how much of the relevant text the retrieval found.
- Message 1 is the Beginner quoting the dialogue. Code writes it, so it has 0 new tokens. The model writes every message after it.
- `messages[i].format_ok` is false when the Expert wrote an `<answer>` (cut out, it is not its job) or when the last message at the cap had no tag.
- `expert_prompt_tokens` is the size of the Expert's longest prompt in the conversation. It includes the dialogue that the Beginner quotes.
- `stop_reason` is `answer_tag` or `cap`.
- `config.conversation_seed` is the seed that was set right before this conversation: `SEED` plus the dialogue id, the same for both Experts.
- There is no hidden text. Every token in `new_tokens` is in `text`. (The pilot 2 file had a `hidden` field for Expert candidates that are not used any more.)
- `final_reply` is the turn that could be sent to the user.

A real file in exactly this format is `results/pilot/pilot3_conversations.jsonl` (6 dialogues, each with Expert A and Expert B, made with the section files below). `06_metrics.py` and `07_judge.py` can be built and tested on it before the full run exists.

## Tests

In `notebook/tests/`, not part of the hand-in:

| File | What it does |
| --- | --- |
| `test_loop.py` | Runs the conversation loop with canned replies in place of the model. Checks every way a conversation can end, that the Beginner never gets a review sentence, and that `05_run.py` saves, sets the seed and does not run a saved conversation again. Takes under a minute, needs no GPU |
| `run_small.py <out dir> 508,1143` | Runs a few dialogues through `02_setup`, `03_data`, `04_methodology` and `05_run` with the real model. About a minute per conversation on a CPU |
| `load_sections.py` | Runs section files as plain Python in one namespace, like the cells of one notebook |
| `check_results.py [file] [ids]` | Checks the file of the full run before anything is built on it: all 60 dialogues with both Experts, complete lines, same first message and seed for both Experts, and a short summary. No model, no data folder |
| `check_text_cells.py` | Lists the text cells that are still to write (lines with "Text to write (" or "writes this text cell") and ends with an error while one is left. Without arguments it reads `notebook/sections`, or give it a built notebook. Run it before the hand-in notebook is built |

Run them from the top folder of the repo, because `03_data.py` looks for `data/` and `results/dialogue_ids.json` there.

## The notebook for the full run

`notebook/run_conversations.ipynb` is built from `02_setup.py`, `03_data.py`, `04_methodology.py` and `05_run.py`. It is what runs on Kaggle for the full run (H). Build it again after a change in one of the four:

    python notebook/build_notebook.py notebook/sections/02_setup.py notebook/sections/03_data.py notebook/sections/04_methodology.py notebook/sections/05_run.py notebook/run_conversations.ipynb
