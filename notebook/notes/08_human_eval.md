# Notes for section 5.4, our own ratings (`08_human_eval.py`). Text: Antonia. Code: Dan

Working material, not part of the hand-in. Facts for the two text cells. The text itself is Antonia's, in her own words.

The decision is in `DESIGN.md`, section 9. Read it first. This file says how the code carries it out.

## Part 1: which conversations we rate

- We rate 30 conversations: 15 dialogues, each with its Expert A and its Expert B conversation.
- 10 of the 15 dialogues are the ones where the judge's answers for A and B are furthest apart (`N_RATED_BY_DIFFERENCE = 10`). 5 are drawn at random from the rest (`N_RATED_AT_RANDOM = 5`, with `random.Random(SEED)`, seed 3407).
- How "furthest apart" is counted, per dialogue: the differences between A and B of the three 1 to 5 scores are added up (0 to 12). A different answer to "fulfilled" adds 4, as much as one score going from 5 to 1. **This weight of 4 is a choice made in the code, not in `DESIGN.md`.** Dan and Antonia: change it or keep it, and say why in the text.
- Equal differences: the dialogue with the lower id comes first, so the choice is the same on every run.
- A dialogue is only a candidate if the judge answered all four questions for both of its conversations.
- Why this choice: the assignment wants the set for the manual check to follow from the judge's findings (`DESIGN.md`, section 9, point 1, and `docs/evidence.md`, row 28). Where the judge sees the biggest difference, its verdict decides most which Expert looks better, so there we check it. The 5 random dialogues show whether the judge also agrees with us where it sees no big difference.
- Weak point to name: the 10 dialogues are not a random sample. Agreement measured on them cannot simply be taken as the agreement on all 120 conversations.

## Part 2: the sheet, and how to fill it in

- `results/human/rating_sheet.csv` has 30 rows in a shuffled order. Columns: `item` (1 to 30), `dialogue` (the dialogue with the user), `review_sentences` (the sentences the dataset marks as relevant, the same ones the judge sees), `reply` (the final reply), and five empty columns: `appropriateness`, `aspect_accuracy`, `sentiment_accuracy`, `fulfilled`, `comment`.
- The sheet does not say which Expert was used. That is only in `results/human/rating_key.csv` (`item`, `dialogue_id`, `expert`). **Do not open the key before you have rated.**
- Each dialogue is in the sheet twice, with two different replies. That is on purpose.
- To rate: open `rating_sheet.csv` in Excel or Google Sheets, save your own copy as `results/human/ratings_<your name>.csv` (for example `ratings_antonia.csv`), and fill in the four columns for all 30 rows. The first three get a whole number from 1 to 5 (1 = not at all, 2 = mostly not, 3 = partly, 4 = mostly, 5 = fully). `fulfilled` gets `yes` or `no`. Do not change `item` and do not sort the rows.
- The four questions are word for word the ones the judge gets. They are at the top of `notebook/sections/07_judge.py` (`JUDGE_CRITERIA`). The rating guide (work package I) should use the same words.
- If the key file is already there, the cell does not write the sheet again. It checks that the choice is still the same and stops if it is not. So ratings can never end up next to other conversations than the ones that were rated.

## Not in the code yet

- Loading the three `ratings_<name>.csv` files and the agreement numbers (Cohen's kappa for yes or no, Spearman for the 1 to 5 scores, work package K). It comes when the sheet exists.

## Checked and not checked (4 Dec)

- `python notebook/tests/test_rating_sheet.py` passes. It uses 20 made-up dialogues with judge scores for which the right choice is known: the 10 dialogues come out in the expected order, 5 more are drawn from the rest, a dialogue with a missing judge answer is left out, the sheet has 30 rows and no Expert column, the key leads back to the right conversations, a second run changes nothing, and a changed choice stops the run.
- Not checked: real judge scores. The judge has not run on real conversations yet.
