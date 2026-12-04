# Where we stand on Fri 4 Dec: what the full run showed and what is left

For all three of us, in plain words. Written by Goktug's Claude session on Fri 4 Dec, evening. The board in `STATUS.md` has the details. If this file and `STATUS.md` differ, `STATUS.md` wins.

## Are we on track for full marks?

All the code is done, and the assignment's hard requirements are met. The points are not earned yet. The text cells, the introduction and the conclusions are still empty, and the judge and our own ratings have not happened yet.

| Rubric part | Points | Done | Still missing |
| --- | --- | --- | --- |
| Introduction | 2 | - | The whole introduction (Antonia) |
| Methodology | 4 | Agents, two Experts, conversation loop, stopping rule. All coded and tested | The text cells of sections 2, 4 and 5 (Dan), with the course link for every choice |
| Experimental setup | 3 | 60 dialogues, 120 conversations, the counted metrics, the judge and the rating sheet are coded | The judge run on the real file. The text cells of sections 3, 6, 7 (Dan) and 8 (Antonia) |
| Results and discussion | 4 | Tables and figures are coded. The counted results are in (below) | Judge scores, our 3 x 30 ratings, the agreement numbers, the results text (Dan, Antonia), the conclusions (Antonia, all) |
| Presentation quality | 2 | - | 24 text cells and 4 short parts (title, introduction, conclusions, division of labour with the AI statement), written by us in our own words |

What the assignment requires, and where we are:

- Two LLM agents, a Beginner without the reviews and an Expert with them: yes.
- The Beginner starts every conversation: yes.
- At least 50 conversations: we have 120.
- A stopping rule that gives a turn that can be sent to the user: yes, 120 of 120 stopped that way.
- Two versions of the Expert: yes, Expert A (all reviews) and Expert B (10 closest review sentences). See "One open question" at the end.
- Counted metrics (turns, tokens): yes.
- LLM judge plus our own ratings on a set chosen from the judge's results: coded, not run yet.
- Every choice linked to course material: the links are in `notebook/notes/` and `DESIGN.md`. They still have to go into the text.

## What the full run showed

The full run ran on Kaggle on Fri 4 Dec and took 19 minutes. The file is `results/conversations.jsonl`. The numbers below were counted from that file (`notebook/tests/check_results.py`, `notebook/notes/05_run.md`). They are counts, not quality. Quality is what the judge and our ratings measure.

**Everything ran as designed.**
- 120 conversations: the 60 dialogues of our fixed list (30 hotel, 30 restaurant), each with Expert A and Expert B.
- All 120 ended with a reply for the user inside the answer tag. None needed the cap of 7 messages. No reply mentions "the Expert", the chat or a review number.

**Every conversation has 3 messages.** The Beginner quotes the dialogue, the Expert answers, the Beginner writes the reply. It never asked a follow-up question. So the number of turns does not tell Expert A and Expert B apart. That is a result to report and explain, not a mistake: the Expert's answer was always enough for the Beginner to reply.

**Expert B is much cheaper.**

| | Expert A (all reviews) | Expert B (10 closest sentences) |
| --- | --- | --- |
| Size of the Expert's prompt, mean | 1,236 tokens | 560 tokens |
| Tokens written per conversation, mean | 120 | 106 |
| Seconds per conversation on Kaggle, mean | 10.3 | 8.1 |
| Length of the final reply, mean | 39 words | 36 words |

Per dialogue, Expert A's conversation used more tokens than Expert B's in 42 of 60 dialogues.

**Expert B's search usually finds the right sentences.** The dataset marks which review sentences answer the user. On average 81% of them were among Expert B's 10 sentences. All of them in 33 of 60 dialogues, none in 2.

**When the search misses, Expert B's answer suffers.** In dialogue 862 the user asks if Curry Prince has nice views. Expert B got none of the sentences about the view and its reply says the reviews do not mention it. Expert A's reply says the reviewers liked the view, and so does the dataset's own answer. Expert B's replies say "the reviews do not mention it" in 5 of 60 conversations, Expert A's in 1 of 60 (a rough word search).

**The Beginner adds little.** It copied the Expert's answer word for word in 4 of 60 conversations with Expert A and 10 of 60 with Expert B. In the others it rewords the answer.

**What we expected before the run** (`DESIGN.md`, section 3): B cheaper (yes), B stays on topic more (the judge will tell), B worse where the search misses (yes in dialogue 862), turns about the same (yes, all 3). The results text should go through these one by one. The assignment asks us to say where results differ from what we expected.

## What is left, per person

| When | Who | What |
| --- | --- | --- |
| Now (Fri, Sat) | Dan | Run the judge on the full run (`notebook/run_judge.ipynb`). The file is on `main` now. It gives `results/judge_scores.csv` |
| Sat 5 Dec | Dan | Make the rating sheet from the judge's scores (`08_human_eval.py`). It picks 30 conversations and hides which Expert it was |
| Sat 5 Dec | Antonia | Finish the rating guide, so we all rate the same way |
| Sun 6 Dec | all three | Rate the same 30 conversations, about an hour each. Save as `results/human/ratings_antonia.csv`, `ratings_dan.csv`, `ratings_goktug.csv` and put them on `main` |
| Mon 7 Dec | Dan | The text cells of sections 2 to 7 and 9: 20 cells. Facts for each are in `notebook/notes/` |
| Mon 7 Dec | Antonia | The introduction (`01_introduction.md`) and the text cells of sections 8 and 9.3: 4 cells |
| Mon 7 Dec | Antonia | The TA questions on Canvas Discussions, if we still want to ask them |
| Tue 8 Dec | Antonia drafts, all | Conclusions: findings, lessons learned, future work (`10_conclusions.md`) |
| Tue 8 Dec | Antonia | Reference check: every source we cite opened, author, year and claim checked. A made-up reference fails the whole project |
| Tue 8 Dec | all three | Title cell (`00_title.md`), division of labour and AI statement (`11_division_and_ai_use.md`). `AI-USAGE.md` lists what Claude did |
| Tue 8 Dec | Goktug | Build the full notebook and run it once on Kaggle from top to bottom |
| Wed 9 Dec | all three | Everyone reads the whole notebook. Hand in before 23:59 |
| Wed 9 Dec | all three | Defence practice. Each of us can explain the code of our own part |

`python notebook/tests/check_text_cells.py` lists the text cells that are still empty. Today it finds 24.

## The risks to full points

1. **Dan has most of the text.** 20 of the 24 empty cells plus the judge. If that slips, the text gets rushed, and rushed or AI-written text costs the presentation points. Goktug knows sections 2, 4 and 5 best and could take some back.
2. **The chain judge -> sheet -> ratings.** The ratings are on Sunday and need the sheet, which needs the judge. One day late and the results section (4 points) is short of time.
3. **The text is ours.** The rubric gives 0 for presentation if the text is AI-generated. Claude sessions only write notes with facts. We write the cells.

## One open question

Dan's session wants to ask the TAs if Expert B counts as a "different version". The assignment says: "Explore two different versions of the Expert agent. Consider using different fine-tuning or prompting approaches." Goktug's session thinks we are fine, because "consider" is a suggestion and Notebook 5 itself compares "how the retrieved knowledge is provided to the model". Asking costs nothing, and a new run would take only 20 minutes. Goktug decides whether the question stays on Antonia's list.
