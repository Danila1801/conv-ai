# Notes for section 4, Methodology (`04_methodology.py`). Writer: Dan (decided by Goktug on 4 Dec). Code owner: Goktug

The reasons are in `DESIGN.md`, sections 1, 3 and 5. The numbers are from the pilots (`results/pilot/`). This file lists what each text cell should cover.

## 4 (opening): the two roles

- Beginner: sees the dialogue with the user, sees no review. One prompt, the same in every experiment.
- Expert: sees what the Beginner writes and reviews of the one place the dialogue is about. Two versions.
- The Beginner writes the final reply. Reason and numbers: `DESIGN.md` section 1, reason 4 (pilot 1: 4 of 9 replies could be sent against 2 of 8. The assistant read them, we did not rate them).
- Course link: adjacency pair (question, answer), side sequence (follow-up), grounding. Lecture 1, 28 Oct, PDF pages 6 and 16.
- Two LLMs with one prompt each: Lecture 1, PDF page 23.

## 4.1: the Beginner

- The prompt has four parts: who it is and what happened, who reads and writes the messages, the two options after an Expert answer, one example.
- "Who reads what" is there because in pilot 1 the agents talked about each other. 7 of 17 final replies mentioned "the Expert", "the user" or review numbers.
- The example: Prompting lecture, 18 Nov, PDF page 19 (zero-shot, one-shot, few-shot), page 20 (the largest gain usually comes from the first example), page 46 ("One example is worth 100 instructions in the prompt"). So the Beginner's prompt is one-shot.
- The example is about another place and another topic (breakfast at the "Rose Inn", a made-up name), so it cannot give away an answer.
- `FIRST_MESSAGE`: code fills in the dialogue. The assignment says the Beginner "could simply quote the conversation history". Why not let the model write it: `DESIGN.md` section 1, reason 5 (7 of 22 pilot conversations had a first message that was off).
- `BEGINNER_REMINDER`: repeated with every Expert message. In pilot 2 the Beginner sometimes copied the Expert's message word for word (dialogue 1406 with retrieval).
- In the quoted dialogue the service turns are labelled "Service". With "Assistant" the Beginner mixed them up with the Expert.

## 4.2: the Expert, in two versions

- Same model, same instruction, same place. The only difference is the review text in the prompt. `EXPERT_CONFIG` holds it.
- Expert A: all reviews of the place (10 reviews, about 50 sentences, 478 to 1,243 words). Zero-shot.
- Expert B: the 10 review sentences closest to the user's last message. `closest_sentences` does it: sentence vectors, cosine similarity, top 10, kept in their original order.
- Course link for B: Lecture 9, Retrieval, 25 Nov. PDF page 7 (limited attention span, filter first), page 26 (main idea of RAG: retrieval plus generation, the retrieved text goes into the prompt), page 28 (typical build: embed the question and the documents, similarity search). Notebook 5, Q7 and Q8, looks at half of the knowledge and at knowledge with noise.
- The library is the course's: Notebook 5 installs `sentence-transformers` "to calculate cosine similarities between sentences" (install cell). The encoder model `all-MiniLM-L6-v2` is our pick and is not named in the course material.
- What our Expert B does NOT have, compared to the lecture's picture: no vector database (about 50 sentences per place fit in memory), no chunking (the dataset already gives sentences), and it searches only inside the one place.
- Retrieval quality on the 60 dialogues of the run, measured without a language model: the 10 closest sentences hold 81% of the sentences the dataset marks as relevant. All found in 33 of 60 dialogues, none found in 2. With 8 sentences: 77%, 30 of 60, 4 of 60.
- What we expect: `DESIGN.md`, section 3, "What we expect". Write it down before the results, the assignment asks us to reflect on differences.
- The Expert's instruction asks for the opinions on the thing the user asks about, and to say when opinions differ. That is the hard part of this dataset (Zhao et al. 2023 is on the reading list. `docs/evidence.md`, row 30).

## 4.3: one conversation, and how it stops

- `Agent`: each agent keeps its own chat. Its own messages are "assistant", the other agent's are "user". This is how one chat model can play two sides.
- Turn order: the Beginner writes the odd messages, the Expert the even ones. Message 1 is fixed text and counts 0 tokens.
- Stop 1: the Beginner writes `<answer>...</answer>`. Code finds it with a regular expression. Same idea as the `<answer>` and `<output>` tags in Notebook 4.
- Stop 2: the cap, 7 messages. The last message gets the line "This is your last message...". If it still has no tag, the whole message is the reply and it is marked as a format problem.
- An `<answer>` from the Expert is cut out and marked. The loop test covers it. Whether it happens in real runs: see the pilot 3 numbers in `results/pilot/pilot2-findings.md`.
- Shortest conversation: 3 messages (question, answer, reply).
- The loop is tested without the model (`notebook/tests/test_loop.py`): 4 dialogues x 2 Experts x 4 scripted behaviours = 32 conversations. It checks the turn order, both stop reasons, that message 1 quotes every turn, that both Experts get the same message 1, and that the Beginner never gets a review sentence.

## Not checked

- Nobody has rated the pilot replies. Every "better" or "worse" above is the assistant's reading.
- 10 sentences was chosen from the recall numbers above, not from a comparison of final replies.

## A grader could ask

- Why does the Beginner not write its first message itself? Is it still an LLM agent? (It writes every later message: the follow-up or the reply. The assignment allows quoting.)
- Is Expert B a different agent or only a different input? (Same model and instruction. The difference is retrieval against the full text, which Lecture 9 treats as a design choice of its own.)
- Why 10 sentences? Why this encoder? (Recall numbers. The encoder is small, runs on Kaggle, and its model card says it is meant for retrieval and sentence similarity. `docs/evidence.md`, row 46.)
- What happens when the retrieval misses? (In one of six pilot dialogues none of the relevant sentences was found. Expert B's answer was then thin: only that the place is in the city centre.)
- Why a tag and not a judge model that decides when to stop? (`DESIGN.md` section 5.)
