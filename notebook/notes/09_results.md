# Notes for section 6, results (`09_results.py`). Writer and code owner: Dan

Working material, not part of the hand-in. Facts for the text cells. The text itself is Dan's, in his own words.

**Parts 1 and 2 have the numbers of the full run of 4 Dec (`results/conversations.jsonl`, 60 dialogues x 2 Experts, Kaggle T4 GPU). `python notebook/tests/test_full_run.py` prints them again. Parts 3 and 4 have no real numbers yet: the judge has not run on the full run, and nobody has rated.**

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

The table of the full run (60 dialogues, each with both Experts):

| metric | A mean | A median | B mean | B median | mean of B - A | B lower | B higher |
| --- | --- | --- | --- | --- | --- | --- | --- |
| messages | 3.0 | 3.0 | 3.0 | 3.0 | 0.0 | 0 | 0 |
| tokens | 119.8 | 119.5 | 105.6 | 104.5 | -14.2 | 42 | 18 |
| beginner_tokens | 53.7 | 52.5 | 49.5 | 48.0 | -4.2 | 33 | 26 |
| expert_tokens | 66.1 | 66.0 | 56.1 | 54.0 | -10.0 | 40 | 19 |
| expert_prompt_tokens | 1235.5 | 1206.0 | 559.5 | 546.5 | -676.0 | 60 | 0 |
| seconds | 10.3 | 9.9 | 8.1 | 8.0 | -2.2 | 47 | 12 |

- All 120 conversations stopped by the answer tag, none by the cap, no format problem.
- Expert B got 81% (80.7%) of the relevant review sentences on average over the dialogues. All of them in 33 of 60 dialogues, at least half but not all in 21, less than half in 6, of which none in 2 (dialogues 862 and 5345).
- The final reply has 39 words on average with Expert A and 36 with Expert B (counted by splitting at spaces, not by the notebook).

For comparison, the test run of 4 Dec (pilot 3, 6 dialogues, on a CPU) gave 123.2 and 93.8 tokens and 74% of the relevant sentences. The direction is the same, the difference in tokens is smaller in the full run.

## Part 2: what the figure shows, and what to discuss

The figure has three parts:

- Left: tokens written in a conversation. One dot per dialogue, Expert A on the x axis, Expert B on the y axis. On the dashed line both are equal. A dot under the line means the conversation with Expert B was shorter.
- Middle: the same for the tokens in the Expert's prompt.
- Right: how many conversations had 3, 5 or 7 messages, per Expert. Blue is Expert A, green is Expert B.

What the full run shows. Each point is a count from the file, not a judgement of quality:

- Every conversation has 3 messages: the Beginner quotes the dialogue, the Expert answers, the Beginner writes the reply. The Beginner never asked a follow-up question, in 120 of 120 conversations. So the number of turns is the same for both Experts and says nothing about the difference between them. This is a result to discuss, not to hide: the assignment asks for turns, we report them, and the tokens show the difference that the turns do not.
- Expert B's prompt is less than half the size of Expert A's (560 against 1236 tokens), in all 60 dialogues. That is by design: B gets 10 sentences, A gets all reviews.
- With Expert B less text was written: 14.2 tokens less per conversation on average. It is not a rule: B wrote less in 42 dialogues and more in 18. Most of the difference is in the Expert's own message (10.0 tokens), less in the Beginner's (4.2).
- Less text is not the same as a better reply. Whether the shorter replies are as good is for the judge and for our own ratings (sections 6.2 and 6.3).
- In the left part of the figure the dots are spread wide around the dashed line. In the middle part all 60 dots lie far under it. So the saving in what the Expert has to read is sure, the saving in what is written is small and differs per dialogue.

Where the search of Expert B misses, and a likely reason (counted by Dan's session on 4 Dec with a short script over the file, not by the notebook):

- In 7 of the 60 dialogues the user's last message names the place, for example "Does Curry Prince offer patrons nice views?". In these 7 the search found 28% of the relevant sentences on average, all of them in 0 dialogues, less than half in 5.
- In the other 53 dialogues it found 88% on average, all of them in 33, less than half in 1.
- The 10 sentences Expert B got explain it. Where the message names the place, 7.6 of the 10 sentences name the place too, on average. Where it does not, 0.9 do. The search looks for sentences close to the message, and a sentence like "Last Friday, my coworkers and I visited CURRY PRINCE" is close to a message with "Curry Prince" in it, whatever the user asked about.
- This is a count on 7 dialogues. It fits what the two worst cases show, it is not a proof.

Two dialogues to quote, both with 0 relevant sentences among the 10:

- Dialogue 862, "Does Curry Prince offer patrons nice views?". The one relevant sentence is "The first positive was the view." All 10 sentences Expert B got name the restaurant, none is about the view. Reply with B: "Unfortunately, there is no information in the reviews about whether Curry Prince offers patrons nice views." Reply with A says reviewers mention the view as a positive. Here B's reply is wrong because of the search, and it is honest about what it saw.
- Dialogue 5345, "Is the service at Charlie Chan known as being good?". Six relevant sentences, none among the 10. Reply with B: "Charlie Chan is generally praised for its high-quality service and affordable menu, but one review mentioned a negative experience." None of the 10 sentences is about the service (one says "a high-quality Chinese restaurant with affordably priced food and drinks"). So this reply sounds right and is not backed by what the Expert was given. The judge sees the relevant sentences, not the 10 sentences, so it cannot notice this.

Replies that say the reviews do not mention the topic (a rough word search, it can miss or over-count): 5 with Expert B (dialogues 862, 957, 1639, 2321, 3965) and 1 with Expert A (dialogue 1840). Goktug's session also counted 5 and 1 (`notebook/notes/05_run.md`). After the judge has run: look at its aspect accuracy and "fulfilled" for these six.

What we expected (from `DESIGN.md`, section 3, read it for the exact words): if the result differs from it, the rubric wants a reflection on why.

## What a grader could ask

- Why a dot plot and not two bars with the means? The two conversations of a dialogue belong together. The dot plot keeps the pair, so one sees in how many dialogues B was shorter, not only the average.
- Why do the axes start at 0? So the distance between the two Experts is not made to look bigger than it is.
- Is the difference significant? We did not test it. We report the mean difference and in how many dialogues it goes each way. With 60 dialogues a sign test would be possible. It is not in the course material, so we left it out.

## Checked and not checked (4 Dec)

- `python notebook/tests/test_metrics.py figure.png` runs the cells on the test-run file, compares the table with numbers counted by hand, and saves the figure. It passes. A dialogue with one conversation missing is left out of the pairs (tested with 11 of the 12 conversations).
- `python notebook/tests/test_full_run.py figure.png` runs the cells on the full run. Every mean is counted a second time from the lines of the file, and the two counts agree. It passes.
- Dan's session looked at the figure made from the full run. With 60 dialogues the dots do not hide each other, and no label overlaps. The right part has one pair of bars at 3 messages and zeros at 5 and 7.
- The counts about the place name and the "not mentioned" replies were made once with a short script. They are not in the notebook and not in a test. If one of them goes into the text, count it again in a notebook cell, so the reader can see where it comes from.
- Parts 3 and 4 below (6.2 and 6.3) have no real numbers yet. The judge has not run on the full run, and nobody has rated.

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
