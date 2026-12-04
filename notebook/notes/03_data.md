# Notes for `03_data.py`

Facts and pointers for the text cells of the data section. Written by Dan's Claude session on 4 Dec 2026.
This is working material, not hand-in text. The text cells are written by Dan in his own words (the rubric gives 0 points for presentation if the content is AI-generated).

All numbers below were measured on 4 Dec 2026 by running `notebook/sections/03_data.py` on a fresh clone of `lkra/dstc11-track5`, unless a line names another source.

## Part 1: the data

- The data is DSTC11 Track 5, from `github.com/lkra/dstc11-track5`. The course notebooks clone the same repository (checked in `course/notebooks/cai2026-27-a1.ipynb`).
- Three files are loaded: `test/logs.json` (the dialogues with the user), `test/labels.json` (for each dialogue: the `target` flag, the pointers to the relevant knowledge, the reference answer), `knowledge.json` (reviews and FAQs per domain and place).
- The test split has 5,475 dialogues. 2,798 of them end in a turn that needs the knowledge base (`target` is true).
- Why the test split: in this repository the train split contains all 2,129 validation dialogues, and no test dialogue is in train or val (`research/sources/split-overlap.txt`, measured 24 Nov).
- The knowledge base has 33 hotels and 110 restaurants with 10 reviews each (`docs/project-brief.md`, section 3, measured 24 Nov).
- The dataset has no id field. A dialogue's id is its position in `logs` and `labels`.
- The files are opened with `encoding="utf-8"`. Without it, Python on Windows reads them with another encoding.

## Part 2: which dialogues are usable

- The rule in `is_usable`: (1) `target` is true, so there is a question and a reference answer, (2) every knowledge item is a review, no FAQ, (3) all knowledge items are about one place.
- Why reviews only: the assignment says the Expert knows the knowledge base with reviews.
- Why one place: the Expert's prompt then holds the reviews of exactly one hotel or restaurant (`DESIGN.md`, sections 2 and 12).
- Result: 1,762 usable dialogues, 1,307 hotel and 455 restaurant. That is 74% hotel.

## Part 3: the draw of 60

- 60 dialogues, 30 hotel and 30 restaurant, drawn with `random.Random(3407).sample`, then sorted.
- Why 60: the assignment asks for at least 50 conversations. Each dialogue is run with both Experts, so 120 conversations. 60 leaves room if a few fail (`DESIGN.md`, section 6).
- Why half and half: the pool is 74% hotel. A plain random draw of 60 would give about 44 hotel and 16 restaurant dialogues.
- Seed 3407 is the seed of the course notebooks (checked: it is in `course/notebooks/cai2026-27-a2.ipynb`).
- `random.Random(seed)` makes its own generator. So the draw does not change when another cell uses random numbers.
- The 60 ids are written out in the cell as `FIXED_IDS`. The cell checks the draw against this list with `assert`. If the data repository or Python's `sample` ever changed, the notebook would stop there and not run on other dialogues without us noticing.
- Why the list stands in the cell and not only in a file: the notebook runs on Kaggle, where the files of our repository are not there. With the list in the cell the check runs everywhere (changed 4 Dec, before that the check needed the file).
- `results/dialogue_ids.json` holds the same list with the place of each dialogue, to read on GitHub. If the file is there, the cell checks that it agrees with `FIXED_IDS`. If it is not there, the cell writes it.
- Checked 4 Dec: with seed 3407 the cell passes with and without the file, and the file it writes is the same as the one in the repo. With another seed (1) it stops with the `assert` message.
- The list is the same as `pick_dialogues(60, 3407)` in `pilot/pilot_v2.py` (checked 4 Dec by running both on the same clone).
- The 60 dialogues are about 39 different places.
- Turns in the dialogue with the user: median 7, shortest 3, longest 17.
- Relevant review sentences per dialogue: median 3, fewest 1, most 12.
- Words in the 10 reviews of a place, over the 60 dialogues: 478 to 1,003, median 715.

## Part 4: who gets what

- The Beginner gets only the dialogue (`format_history`). The service's turns are labelled "Service". In the first pilot they were labelled "Assistant", and the Beginner mixed them up with the Expert (`results/pilot/pilot1-findings.md`, question 1).
- The Expert gets all reviews of the place (`review_sentences`), not only the marked ones (`DESIGN.md`, section 2).
- Only the evaluation gets the review sentences that the dataset marks as relevant (`gold_review_sentences`) and the reference answer. The judge and the human raters see them. The agents never do.
- The example the notebook prints: dialogue 65, the restaurant Bedouin. The user asks if the location is convenient. The place has 10 reviews with 62 sentences. One sentence is marked as relevant.

## To be able to explain in the defence

- What `target` means, and what a knowledge pointer holds (`domain`, `entity_id`, `doc_id`, `sent_id`, `doc_type`).
- Why `random.Random(seed)` and not `random.seed(seed)`.
- Why the list is sorted, and what the `assert` protects against.
- Why FAQ dialogues and dialogues about two places are left out, and how many are left (1,762 of 2,798).
- Why the draw is 30 and 30 when the pool is 74% hotel.
