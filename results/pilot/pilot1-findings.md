# Pilot 1: what the first run showed

Written 4 Dec 2026 from the Kaggle run of `pilot/pilot.ipynb` (Qwen3-1.7B). Goktug uploaded the PDF print of that run to his Claude session.

## What we have from the run

- A PDF print of the notebook output. Its text is in `pilot1_output.txt`.
- The print holds **17 of the 24 conversations**. It stops in the middle of dialogue 2543. The sixth dialogue (3502) and the summary table are not in it.
- The file `pilot_conversations.jsonl` was not saved from Kaggle. So the numbers below were counted from the printed text.

The 17 conversations: dialogues 508, 1143, 1406 and 2122 in all four combinations, and dialogue 2543 with Expert A and the Beginner as writer.

## The numbers

| Who writes the reply | Expert | Conversations | Messages (mean) | New tokens (mean) | Seconds (mean) | Ended by tag | Ended by cap | Messages with a format problem |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Beginner | A | 5 | 3.0 | 168 | 14.1 | 5 | 0 | 0 |
| Beginner | B | 4 | 4.5 | 430 | 32.2 | 3 | 1 | 3 |
| Expert | A | 4 | 5.5 | 306 | 26.1 | 3 | 1 | 0 |
| Expert | B | 4 | 4.0 | 338 | 26.2 | 4 | 0 | 0 |

How it was counted: a script read the "message" lines and the "FINAL REPLY" lines of the printed output.

## The six questions of DESIGN.md, section 11

### 1. Do the agents keep their roles? No, not with these prompts.

Three things went wrong, and they have the same cause: the agents did not know who reads their messages.

- **They talk about each other, not to each other.** The Beginner writes "What is the expert's response?" or "What should I ask the Expert?" to the Expert itself. The Expert writes "The Expert has provided the details" about itself (dialogue 1143).
- **This wording ends up in the reply for the user.** 7 of the 17 final replies mention the Expert, speak about "the user" in the third person, or cite review numbers. Example, dialogue 1143, Expert A, Beginner writes: "The Expert has confirmed that Hamilton Lodge meets the user's criteria". A reply like that cannot be sent to a user.
- **The Beginner mixes up the service's turns in the dialogue with the Expert.** The dialogue was printed with "Assistant:" in front of the service's turns. In dialogue 1143 the Beginner then writes "The Expert has provided the details for Hamilton Lodge", which was the service's turn in the dialogue with the user.

One more problem:

- **The Beginner sometimes passes on the wrong turn.** The dialogues are long (17 turns in dialogue 1143) and cover several topics (train, hotel, restaurant). In dialogue 1406 with Expert B the Beginner asked about "restaurants in Ely that serve Asian Oriental cuisine", which was an earlier turn. The user's last message was "What is the view like?". The final reply then answered the wrong question.

We found no case where the Beginner invented a review fact. Where the content was wrong, the Beginner had passed on what the Expert said, or had asked about the wrong turn.

### 2. Does Expert B keep to the steps and the `<output>` tag? No.

Expert B wrote a first answer in 8 conversations. In none of them did it write the steps outside the tag and the answer inside it.

| What Expert B did in its first answer | How often (of 8) |
| --- | --- |
| No `<output>` tag at all. The Beginner got the steps | 1 |
| Steps inside the tag. The Beginner got a list of review sentences, not an answer | 3 |
| No steps. Only a short answer inside the tag | 4 |

The second and third row are read off the printed text: the code marks a missing tag as a format problem, and these messages are not marked.

Where steps were written, they were often wrong. In dialogue 508 (question about the view) Expert B listed six sentences. Three were not about the view (noise, breakfast, a quiet room). It marked "the location and guests were very quiet" as negative. It counted "3 positive, 4 negative" for a list of three and three. The final reply then told the user that there are "negative reviews about the view", which is not in the reviews.

So the expectation in DESIGN.md, section 3 (B gets the sentiment right more often) does not hold in this pilot. Four steps and a tag in one answer are too much for the 1.7B model.

### 3. Does the conversation end with the tag, and after how many messages? Yes.

15 of 17 conversations ended with the `<answer>` tag, 2 at the cap. The shortest form (3 messages when the Beginner writes, 4 when the Expert writes) happened in 13 of 17. The stopping code did its job in every case.

### 4. How many seconds does a conversation take? About 24.

408 seconds for 17 conversations. A Beginner message took about 3 seconds, an Expert message about 7, a long Expert B message up to 24. For 120 conversations that is under one hour on Kaggle. Time is not a limit for this project.

### 5. How many tokens is the Expert's prompt? Not in the print.

The summary table is missing. Measured on 4 Dec with the new prompts: 1,230 tokens for dialogue 508 (10 reviews, 681 words). The model's context is 32,768 tokens, so the reviews fit easily.

### 6. Who should write the final reply? The pilot leans to the Beginner.

| | Beginner writes (9 conversations) | Expert writes (8 conversations) |
| --- | --- | --- |
| Replies that could be sent as they are and answer the last question | 4 | 2 |
| Replies that do not answer the user's last question | 2 (both with Expert B) | 0 |
| Messages per conversation with Expert A | 3.0 | 5.5 |

This was judged by reading the printed replies against the relevant review sentences. The reading was done by the assistant in Goktug's session, on a small set. It is a first impression, not a result. A person should read the replies before any of these counts is used.

What speaks against the Expert as writer:
- The Beginner's "the answer covers it" message added nothing. In 7 of 8 conversations it agreed or repeated the Expert. This fits the risk named in DESIGN.md, section 1.
- In dialogue 508 with Expert A the two agents repeated themselves word for word (messages 3, 5 and 7 are the same, 4 and 6 are the same) until the cap stopped them at message 8.
- It costs one more message every time.

## Other things we saw

- **The Expert drifts to other topics.** Asked about the view, Expert A also reported noise (dialogue 508) and staff (dialogue 1143). All 10 reviews are in its prompt, about 50 sentences, and only 2 to 5 are about the question.
- **The print of message 1 can hide text.** The print function shows only the last paragraph of message 1. In dialogue 1143 the Beginner wrote 102 tokens and one line is shown. The saved file would have had all of it.

## What this means for the design

1. The prompts have to say who reads each message, single out the user's last message, and tell the writer to speak to the user. Pilot 2 tests this.
2. Expert B needs a different build. DESIGN.md, section 3, already says what to do if the model does not keep the step format: fewer steps. Pilot 2 tests three ways (`pilot/pilot_v2.py`).
3. The Beginner writes the final reply, unless the group decides otherwise.
4. When running on Kaggle, download `pilot_conversations.jsonl` from the Output tab. A PDF print cuts the output.
