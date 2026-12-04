# Notes for section 6, results (`09_results.py`). Writer and code owner: Dan

Working material, not part of the hand-in. Facts for the text cells. The text itself is Dan's, in his own words.

**All numbers below are from the test run of 4 Dec (pilot 3): 6 dialogues x 2 Experts, on a CPU. They are here to show what the cells print. Replace every number after the full run.**

## Part 1: how to read the table (section 6.1)

- `pairs` has one row per dialogue, with its Expert A and its Expert B conversation next to each other. A dialogue that has only one of the two conversations is left out, so a failed conversation does not count as a zero.
- Expert A and Expert B ran on the same dialogue, with the same first message and the same seed (`SEED` + dialogue id). So the difference inside a row comes from the Expert. This is why the table has the column "mean of B - A" and the two columns that count dialogues.
- Columns of `summary`:
  - "A mean", "A median", "B mean", "B median": per Expert, over the dialogues.
  - "mean of B - A": the difference per dialogue, then the mean. Negative means Expert B needed less.
  - "dialogues with B lower" / "dialogues with B higher": in how many dialogues B was below or above A. The rest are ties.
- Mean and median are both there because a few long conversations can pull the mean up.
- The second table (`stops`) says per Expert how many conversations ended by the answer tag, how many by the cap, and in how many a message broke the format.
- The two printed lines are about Expert B only: how much of the relevant text its 10 sentences held.

Test-run numbers (pilot 3, 6 dialogues):

| metric | A mean | A median | B mean | B median | mean of B - A | B lower | B higher |
| --- | --- | --- | --- | --- | --- | --- | --- |
| messages | 3.0 | 3.0 | 3.0 | 3.0 | 0.0 | 0 | 0 |
| tokens | 123.2 | 130.5 | 93.8 | 96.5 | -29.3 | 5 | 1 |
| beginner_tokens | 54.3 | 54.5 | 45.5 | 46.0 | -8.8 | 5 | 1 |
| expert_tokens | 68.8 | 66.5 | 48.3 | 50.5 | -20.5 | 5 | 1 |
| expert_prompt_tokens | 1293.0 | 1242.5 | 685.0 | 647.0 | -608.0 | 6 | 0 |
| seconds | 53.5 | 54.9 | 37.7 | 39.1 | -15.9 | 5 | 1 |

- All 12 conversations stopped by the answer tag, none by the cap, no format problem.
- Expert B got 74% of the relevant review sentences on average over the dialogues. All of them in 3 of 6 dialogues, none in 1 (dialogue 2122, 0 of 5).

## Part 2: what the figure shows, and what to discuss

The figure has three parts:

- Left: tokens written in a conversation. One dot per dialogue, Expert A on the x axis, Expert B on the y axis. On the dashed line both are equal. A dot under the line means the conversation with Expert B was shorter.
- Middle: the same for the tokens in the Expert's prompt.
- Right: how many conversations had 3, 5 or 7 messages, per Expert. Blue is Expert A, green is Expert B.

Things the test run suggests. Check each one against the full run before you write it:

- Every conversation had 3 messages: the Beginner quotes the dialogue, the Expert answers, the Beginner writes the reply. The Beginner never asked a follow-up question. So the number of turns is the same for both Experts and says nothing about the difference between them. This is a result to discuss, not to hide: the assignment asks for turns, we report them, and the tokens show the difference that the turns do not.
- Expert B's prompt is about half the size of Expert A's (685 against 1293 tokens). That is by design: B gets 10 sentences, A gets all reviews.
- With Expert B less text was written, by the Expert and also by the Beginner.
- Less text is not the same as a better reply. Whether the shorter replies are as good is for the judge and for our own ratings (sections 6.2 and 6.3).
- The retrieval missed all relevant sentences in one of six dialogues. Goktug's session read the reply there as thin. After the judge has run: compare the judge's scores for Expert B where `gold_found` is low and where it is high.

What we expected (from `DESIGN.md`, section 3, read it for the exact words): if the result differs from it, the rubric wants a reflection on why.

## What a grader could ask

- Why a dot plot and not two bars with the means? The two conversations of a dialogue belong together. The dot plot keeps the pair, so one sees in how many dialogues B was shorter, not only the average.
- Why do the axes start at 0? So the distance between the two Experts is not made to look bigger than it is.
- Is the difference significant? We did not test it. We report the mean difference and in how many dialogues it goes each way. With 60 dialogues a sign test would be possible. It is not in the course material, so we left it out.

## Checked and not checked (4 Dec)

- `python notebook/tests/test_metrics.py figure.png` runs the cells on the test-run file, compares the table with numbers counted by hand, and saves the figure. It passes. A dialogue with one conversation missing is left out of the pairs (tested with 11 of the 12 conversations).
- Dan's session looked at the figure made from the test-run file. Labels do not overlap.
- Not checked: the full run. With 60 dialogues the dots can lie on top of each other, look at the figure again then.
- Parts 3 and 4 below (6.2 and 6.3) have no real numbers yet. The judge has not run on real conversations, and nobody has rated.

## Part 3: what the judge says (section 6.2). Writer: Dan

- `judge_summary`: one row per question of the judge. "A mean" and "B mean" over the dialogues where the judge answered everything for both Experts. For `fulfilled` the mean is the share of replies the judge said yes to. "mean of B - A" and the two counting columns are read as in 6.1.
- `by_retrieval`: only the conversations with Expert B, in two groups: its 10 sentences held all relevant sentences, or not all. The judge's mean per group, and how many conversations are in each group. This is the check Goktug's session asked for: if Expert B is judged worse mostly where the retrieval missed something, the retrieval explains the difference to Expert A. If it is judged the same in both groups, the reason is somewhere else.
- The figure: left the three scores per Expert, right the share of "fulfilled". Two parts because the scales differ (1 to 5, and 0 to 1). Blue is Expert A, green is Expert B, as in 6.1.
- To say in the text: which Expert the judge prefers and by how much, on which question the difference is biggest, in how many dialogues it goes the other way, and whether that is what the group expected (`DESIGN.md`, section 3, "What we expect"). If not, why.
- Limits to name: the judge only sees the relevant review sentences, the groups of `by_retrieval` can be small, and no significance test was made.

## Part 4: do we agree with the judge (section 6.3). Writer: Antonia

Facts in plain words, because the text is Antonia's:

- The cell reads the three filled-in sheets `results/human/ratings_antonia.csv`, `ratings_dan.csv`, `ratings_goktug.csv`. If one is missing it only prints who is missing, and the notebook goes on.
- It checks every sheet: 30 rows, scores are whole numbers from 1 to 5, `fulfilled` is yes or no. If not, it stops and names the rater.
- "we" is our common answer per conversation: for a score the mean of the three of us, for yes or no the majority.
- "judge" is the judge's answers for the same 30 conversations.
- The table `agreement` has four rows: each pair of us, and "we and judge". Columns:
  - "same answer, fulfilled": the share of the 30 conversations where both gave the same yes or no.
  - "kappa, fulfilled": Cohen's kappa. It is the same share, corrected for the agreement two raters would reach by chance. 1 is full agreement, 0 is what chance gives. It is in the Evaluation lecture (13 Nov, PDF page 19, noted in `DESIGN.md`, section 9).
  - "Spearman, ..." for each of the three scores: the rank correlation, from -1 to 1. Notebook 3 uses it to compare metrics (Q7).
- Why both the share and kappa: if nearly every reply is "yes", two raters agree often by chance. Then the share is high and kappa can still be low. Seeing both shows which case it is.
- If a rater (or the judge) gives the same value in all 30 rows, kappa or Spearman cannot be computed and the table shows NaN. That is not a bug, say what happened.
- The second table (`experts_compared`) answers the main question of this part: on the conversations we rated, do we and the judge see the same difference between Expert A and Expert B? Rows are the Experts, columns are our mean and the judge's mean per question.
- To say in the text: how well we agree with each other (if we do not agree, the questions were unclear, not only the judge), how well we agree with the judge, and whether the judge's preference in 6.2 holds on the conversations we checked.
- Limit to name: 10 of the 15 dialogues were chosen because the judge saw a big difference there, so this is not a random sample of the 120 conversations.

Checked (4 Dec): `python notebook/tests/test_agreement.py` passes with made-up ratings for which the answer is known: two identical sheets give kappa 1 and Spearman 1, a mirrored sheet gives Spearman -1, and two sheets with the same yes or no in 24 of 30 rows give a share of 0.8 and kappa 0.6. Missing sheets do not stop the notebook. A score of 7 does, with the rater's name.
