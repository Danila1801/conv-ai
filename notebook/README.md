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
| `08_human_eval.py` | Experimental setup | Antonia (text), Dan (code) | Which conversations we rated and why, the rating guide, the agreement numbers |
| `09_results.py` | Results | Dan | Tables, figures, what we found |
| `10_conclusions.md` | Conclusions | Antonia drafts, all | Findings, lessons learned, future work |
| `11_division_and_ai_use.md` | Division of labor, AI statement | all | One paragraph each |

A file is created by its owner when the work starts. If you need something in a file that is not yours, write it under "Requests" in `coordination/STATUS.md`, or in the body of your commit message.

## Who writes the text

The rubric gives 0 points for presentation if the content is AI-generated, and the code has to be authored by us. So:

- The text cells are written by the owner, in their own words.
- A Claude session may put facts, numbers and pointers to the course material in `notebook/notes/<section>.md`. That folder is working material and is not part of the hand-in.
- Code that a Claude session wrote is read, run and understood by its owner before it goes into the hand-in. What Claude did is logged in `coordination/AI-USAGE.md`.

## What the sections pass to each other

`02_setup.py` gives: the settings (`SEED`, `MODEL_NAME` and so on) and `generate(messages, max_new_tokens)`.

`03_data.py` gives: `logs`, `labels`, `knowledge_base`, the list `DIALOGUE_IDS`, and the functions `format_history`, `review_sentences` and `gold_review_sentences`. Working versions of all of these are in `pilot/pilot_v2.py`.

`05_run.py` gives the file `results/conversations.jsonl`. One line is one conversation:

    {"dialogue_id": 508, "domain": "hotel", "entity_id": "7", "entity_name": "ARCHWAY HOUSE",
     "expert_version": "A", "final_writer": "beginner",
     "config": {"model": "Qwen/Qwen3-1.7B", "seed": 3407, "max_messages": 7, ...},
     "history": [{"speaker": "U", "text": "..."}, {"speaker": "S", "text": "..."}],
     "gold_reviews": ["..."], "reference_response": "...",
     "messages": [{"n": 1, "agent": "beginner", "text": "...", "hidden": "",
                   "new_tokens": 22, "seconds": 8.2, "format_ok": true}],
     "final_reply": "...", "stop_reason": "answer_tag", "n_messages": 3,
     "n_new_tokens": 161, "seconds": 63.3, "expert_prompt_tokens": 1230}

- `history` is the dialogue with the user. Its last turn is the request.
- `gold_reviews` are the review sentences the dataset marks as relevant. The agents never see them. The judge and the human raters do.
- `messages[i].hidden` is work the Expert did that the Beginner did not get. Its tokens are counted in `new_tokens`.
- `stop_reason` is `answer_tag` or `cap`.
- `final_reply` is the turn that could be sent to the user.

A real file in this format, from the second pilot, is `results/pilot/pilot2_conversations.jsonl` (24 conversations). `06_metrics.py` and `07_judge.py` can be built and tested on it before the full run exists.
