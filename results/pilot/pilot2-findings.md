# Pilots 2 and 3: what the test runs after pilot 1 showed

Written 4 Dec 2026 by Goktug's Claude session. All runs: Qwen3-1.7B, thinking off unless said, temperature 0.7, on a CPU in that session. The replies were read by the assistant. Nobody has rated them, so every "better" and "worse" below is a reading, not a result.

Pilot 1 left three things to fix (`pilot1-findings.md`): the agents talked about each other, the Beginner sometimes passed on the wrong turn, and Expert B did not keep its step format. Each run below changed one thing.

| Run | File | What was new | Conversations |
| --- | --- | --- | --- |
| Pilot 2 | `pilot2_conversations.jsonl` | Prompts that say who reads each message. Three candidates for Expert B | 12 (3 dialogues x 4 Experts) |
| Pilot 3a | `pilot3a_conversations.jsonl` | One example in the Beginner's prompt, a reminder with every Expert message. Expert B is retrieval | 10 (5 dialogues x 2 Experts) |
| Pilot 3b | `pilot3b_conversations.jsonl` | Message 1 is fixed text written by code. Run with the notebook section files | 12 (6 dialogues x 2 Experts) |
| Pilot 3 | `pilot3_conversations.jsonl` | Expert A gets its reviews without numbers. This is the setup of the full run | 12 (6 dialogues x 2 Experts) |

The dialogues are the six of pilot 1: 508, 1143, 1406, 2122, 2543, 3502.

## Pilot 2: which Expert B

Code: `pilot/pilot_v2.py`. The Beginner writes the final reply in all of them.

- **A**: all reviews, plain instruction.
- **B_steps**: two model calls. The first lists the review sentences that matter, the second answers from that list.
- **B_retrieval**: the prompt holds only the 8 review sentences closest to the user's last message (sentence vectors, cosine similarity).
- **B_thinking**: as A, with Qwen3's thinking mode on for the Expert.

| Expert | Messages (508, 1143, 1406) | New tokens (mean) | Expert prompt tokens | Ended by tag |
| --- | --- | --- | --- | --- |
| A | 3, 7, 3 | 186 | 1,230 to 1,591 | 2 of 3 (one cap) |
| B_steps | 5, 3, 3 | 405 | 1,598 to 1,715 | 3 of 3 |
| B_retrieval | 3, 3, 5 | 150 | 547 to 786 | 3 of 3 |
| B_thinking | 5, 3, 3 | 475 | 1,270 to 1,413 | 3 of 3 |

What the reading showed:

- **B_steps**: the list of sentences from the first call was poor. In dialogue 508 (the view from the rooms) the answer went on to noise and comfort. It costs the most prompt tokens and more than twice the new tokens of A.
- **B_thinking**: no format problem, because the tokenizer cuts the reasoning off. It wrote 2.6 times the tokens of A. The replies were not better than A's in these three dialogues.
- **B_retrieval**: the shortest prompt and the fewest tokens. In 508 its reply stayed on the view. In 1406 its reply was wrong, but the cause was message 1 (next section), not the retrieval.

Three dialogues cannot rank three methods. Retrieval was chosen because it is the only candidate that makes the Expert cheaper, it needs no output format, it can be checked without a language model, and it has its own lecture (Lecture 9) and notebook (Notebook 5).

**How much of the relevant text does the retrieval find?** Measured on the 60 dialogues of the full run (`pick_dialogues(60, 3407)`), same encoder, no language model involved:

| Sentences given to Expert B | Share of the dataset's relevant sentences among them (mean) | Dialogues with all found | Dialogues with none found |
| --- | --- | --- | --- |
| 8 | 77% | 30 of 60 | 4 of 60 |
| 10 | 81% | 33 of 60 | 2 of 60 |

So the full run uses 10.

## Pilots 2 and 3a: why message 1 became fixed text

In both runs code quoted the dialogue and the Beginner model added one sentence on what the user wants. In 7 of the 22 conversations that sentence was off:

- 3 times it said the Expert had not answered yet ("The Expert has not provided information about the view", dialogue 1143 in pilot 2). The Expert had not been asked yet.
- 3 times it asked about two places ("the view at Saigon City and Kymmoy", dialogue 1406). The Expert only has the reviews of Saigon City.
- 1 time it copied a service turn ("I am not finding anything related to the view, can you please tell me where you are dining?", dialogue 1406, pilot 3a, Expert B).

In 6 of those 7 the final reply had a clear fault. Twice it gave "facts" about Kymmoy that no review holds. Once Expert B said the reviews do not mention the view, although all 4 relevant sentences were in its prompt. Three times the reply was confused about who it speaks to ("You can't provide information about...", "The service response didn't include that info").

A second reason: with a model-written sentence, Expert A and Expert B do not get the same question, so a difference in their replies can come from message 1.

From pilot 3b on, message 1 is `FIRST_MESSAGE` in `notebook/sections/04_methodology.py`: the quoted dialogue, the user's last message once more, and "What do the reviews say about this?".

## Pilot 3b: the section files, with numbered reviews for Expert A

All 12 conversations ended by the tag after 3 messages. No reply mentioned the Expert.

One fault was left. Expert A's reviews were labelled "Review 1:", "Review 2:" in its prompt. In 2 of its 6 answers the Expert cited those numbers, and in dialogue 1143 the Beginner copied the answer word for word, so the final reply said "Review 1 and Review 7 note that". Expert B's sentences had no numbers. So the two Experts differed in the layout of their prompt too, not only in the amount of text. For pilot 3 the labels were removed: both get plain lines that start with "-".

## Pilot 3: the setup of the full run

Made with `notebook/sections/02_setup.py`, `03_data.py` (Dan's), `04_methodology.py` and `05_run.py`, through `notebook/tests/run_small.py`.

| Expert | Conversations | Messages | New tokens (mean) | Expert prompt tokens (lowest, mean, highest) | Ended by tag | Messages with a format problem |
| --- | --- | --- | --- | --- | --- | --- |
| A, all reviews | 6 | 3 in all 6 | 123 | 1,199, 1,293, 1,469 | 6 | 0 |
| B, 10 closest sentences | 6 | 3 in all 6 | 94 | 583, 685, 831 | 6 | 0 |

Share of the dataset's relevant sentences among Expert B's 10: 4 of 4, 3 of 4, 4 of 4, 0 of 5, 2 of 2, 2 of 3 (dialogues 508, 1143, 1406, 2122, 2543, 3502).

What works:

- Every conversation ends by the answer tag. No reply mentions the Expert, the chat or a review number.
- Expert B's prompt is about half of Expert A's, and its conversations have fewer new tokens.
- **The seed.** Dialogue 2543 was run a second time in a new process, with both Experts. All messages were the same, word for word. This was on a CPU. It is not tested on a GPU.

What is still weak (the assistant's reading, to be measured by the judge and by us):

- **No follow-up questions.** 12 of 12 conversations have 3 messages. The number of turns will hardly differ between the Experts.
- **The Beginner adds little.** It rewords the Expert's answer. In 2 of 12 (dialogue 3502, both Experts) it copied the answer word for word.
- **The replies read like a report** ("Several reviews mention..."). They answer the question, but they do not speak to the user the way the dataset's reference answers do.
- **The Expert sometimes says things the reviews do not say.** Expert B on dialogue 3502: "Some report strong water pressure". Both relevant sentences it had say the pressure is low. Expert A on dialogue 1143 gave the user's own question as if it were a quote from a review.
- **Both Experts add side topics.** On dialogue 508 (the view) both mention how quiet the room is.
- **When the retrieval misses, Expert B is thin.** On dialogue 2122 none of the 5 relevant sentences was among its 10. Its answer only says the place is in the city centre. Expert A found the sentence about the river.

These six dialogues were picked by hand in pilot 1, and the prompts were tuned on them. Three of them (508, 1143, 3502) are also in the list of 60 for the full run (`results/dialogue_ids.json`). So for 3 of the 60 dialogues the prompts were written with their conversations in view. That is worth one sentence in the notebook.
