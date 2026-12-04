# Design decisions

Draft 3, 4 Dec 2026. Work package A. Not agreed by the group yet.

**What draft 3 changes, and why.** Two pilots ran (`results/pilot/pilot1-findings.md` and `pilot2-findings.md`). Four choices changed because of them. They were proposed by Goktug's Claude session from the pilot results and are used as the default from now on. Each of us can still say no:

| # | Section | Draft 2 | Draft 3 | Why |
| --- | --- | --- | --- | --- |
| 1 | 1 | Who writes the final reply was open | The Beginner writes it | In pilot 1 it gave more replies that could be sent, and shorter conversations. When the Expert wrote, the Beginner only agreed |
| 2 | 1 | The Beginner model adds a sentence to message 1 | Message 1 is fixed text with the dialogue quoted by code | The model's sentence was off in 7 of 22 conversations, and in 6 of those the final reply had a clear fault. A fixed message also gives both Experts the same input |
| 3 | 3 | Expert B works in steps (chain-of-thought) | Expert B gets only the review sentences closest to the question (retrieval) | Expert B kept the step format in 0 of 8 conversations in pilot 1. Lecture 9 and Notebook 5 came out after draft 2 |
| 4 | 1, 3 | Prompts described the role | Prompts also say who reads each message, and the Beginner's prompt has one example | 7 of 17 final replies in pilot 1 talked about "the Expert" and could not be sent |

Still waiting for the TAs: sections 2 and 10. No answer yet, so the defaults hold.

Each decision is written the same way: what we chose, why, what else we could have done, which course material it connects to, and what would make us change it. Numbers that we picked ourselves are marked "our setting". They sit at the top of the notebook as variables.

Sources are marked: (checked) = opened and confirmed, (measured) = we ran it, (to re-check) = taken from our reading notes, has to be opened again before it becomes a reference in the notebook.

## 1. Roles: who sees what, and who writes the final reply

**Chosen.**
- The Beginner sees the dialogue with the user. It does not see any review. Its prompt is the same in every experiment, so only the Expert changes.
- Message 1 is the Beginner's. It is fixed text: the dialogue with the user, word for word, the user's last message once more on its own line, and the question "What do the reviews say about this?". Code writes it. The model writes every message after it.
- The Expert sees what the Beginner writes, plus reviews of the place. It answers the Beginner.
- After an Expert answer the Beginner does one of two things: it asks one follow-up question, or it writes the reply for the user. The shortest conversation is 3 messages.
- Each prompt says who reads the agent's messages and who writes the ones it gets. The Beginner's prompt has one example of an Expert answer and a good reply.

**Why.**
1. It is what the assignment describes: the Beginner starts and "could simply quote the conversation history", the Expert knows the reviews, the Beginner does not.
2. The Beginner has no reviews, so what it needs has to come through the conversation. That is why the conversation is needed and why the number of turns means something.
3. It follows how conversation is described in Lecture 1 (Conversation and its Structure, 28 Oct, PDF pages 6 and 16): the Beginner's question and the Expert's answer are an adjacency pair, a follow-up is a clarification sub-dialogue, and the final reply shows that the Beginner understood the Expert (grounding). Same ideas in Jurafsky and Martin, chapter "Conversation and its Structure", release of 19 Aug 2026, sections on grounding and on subdialogues (checked).
4. **The Beginner writes the reply** because pilot 1 leaned that way: 4 of 9 replies could be sent as they were, against 2 of 8 when the Expert wrote (read by the assistant, not rated by us). With Expert A the conversations had 3.0 messages on average against 5.5. When the Expert wrote, the Beginner's "the answer covers it" message agreed with or repeated the Expert in 7 of 8 conversations. The Post-training lecture describes this pull to agree for a model and its user (sycophancy, 20 Nov, PDF pages 30 and 31). That we see it between two agents is our own observation.
5. **Message 1 is fixed text** because the model-written version failed too often. In pilots 2 and 3a the Beginner model wrote a sentence on what the user wants. In 7 of 22 conversations the sentence was off: it said the Expert had not answered yet (3), it asked about a second place the Expert has no reviews of (3), or it copied a service turn (1). In 6 of those 7 the final reply had a clear fault: it gave "facts" about the second place, it said the reviews do not mention the topic although they do, or it was not written to the user. These counts are the assistant's reading of `results/pilot/pilot2_conversations.jsonl` and `pilot3a_conversations.jsonl`, not ratings by us. The dialogues are long, up to 17 turns in our pilot set, and cover several topics. The Post-training lecture (20 Nov, PDF page 36) showed that models do worse when the information comes over several turns, and that giving all of it in one message restores the performance. Our message 1 does that, and it repeats the user's last message on its own line. Second reason: with a fixed message, Expert A and Expert B get exactly the same question, so a difference in the replies comes from the Expert.
6. **The prompts say who reads what** because in pilot 1 the agents talked about each other ("the Expert has confirmed") and not to each other. The service's turns in the quoted dialogue are called "Service", not "Assistant", because the Beginner mixed them up with the Expert.
7. **One example in the Beginner's prompt** because the Prompting lecture says one example is worth more than many instructions, and that the first example gives the largest gain (18 Nov, PDF pages 19, 20 and 46). The example is about another place and another topic (breakfast), so it cannot leak an answer.
8. Two LLMs with one prompt each, talking to each other, is how the synthetic dialogues in Lecture 1 were made (PDF page 23).

**Other options.**
- The Expert writes the reply after the Beginner agrees (draft 2, option 2). Tried in pilot 1, see reason 4.
- The Beginner model writes message 1. Tried in pilots 2 and 3a, see reason 5.
- The Expert answers the user directly and the Beginner checks nothing. Then the Beginner adds nothing and every conversation is two messages long.
- A free discussion without fixed jobs. Hard to stop, and a small model drifts.

**Known weak point.** In pilot 3 all 12 conversations had 3 messages: the Beginner never asked a follow-up question, and in 2 of 12 it copied the Expert's answer word for word. So the number of turns will hardly differ between the Experts, and the Beginner adds little beyond the wording. We report the turns anyway, with how often a follow-up happened. If the group wants the Beginner to check more, its prompt has to change before the full run.

## 2. How the Expert gets the reviews (waits for TA, question 1)

**Chosen.** Which place the dialogue is about comes from the dataset label (`entity_id`). Both Experts work from the 10 reviews of that place: between 478 and 1,243 words, median 760 (measured). What they get from those reviews is the difference between Expert A and Expert B (section 3). The review sentences that the dataset marks as relevant for the dialogue are **not** given to either Expert. We keep them for the evaluation.

**Why.**
1. "The Expert should be aware of the knowledge base" is true under both readings of the assignment.
2. All reviews of a place fit in the prompt. With the quoted dialogue the Expert's prompt was 1,199 to 1,591 tokens in the pilots (measured). The model's context is 32,768 tokens (model card, checked).
3. The Expert has real work: find the sentences that matter among about 50. That is what makes it the expert.
4. The marked sentences stay independent, so the judge and we can check the final reply against them. For Expert B they also tell us how much of the relevant text its retrieval found.

**Other options.**
- Give the Expert only the marked sentences, as Notebooks 1 and 4 do (`get_reviews`, `knowledge2sources`). Simplest, and the course does it. But the Expert then has almost nothing to do, and the TAs may read it as a shortcut.
- Retrieval over the whole knowledge base, all 143 places. Then finding the right place is one more step that can fail and would need its own evaluation.

**Would change it:** if the TAs say the marked sentences are expected, we switch to `knowledge2sources`.

We only use dialogues about one place whose knowledge is reviews (no FAQs). There are 1,762 of those in the test split (measured).

## 3. The two Expert versions

**Chosen.**
- **Expert A, all reviews.** All 10 reviews of the place are in the prompt, about 50 sentences. A plain instruction (zero-shot): answer the Beginner's question from the reviews in two or three sentences.
- **Expert B, retrieval.** Same model, same instruction, same place. Its prompt holds only the 10 review sentences that are closest in meaning to the user's last message (our setting). Closeness is the cosine similarity between sentence vectors from a small sentence encoder (`all-MiniLM-L6-v2`).

**Why.**
1. Only one thing differs between A and B: which review text is in the prompt. So a difference in the results can be explained.
2. It tests a claim from Lecture 9 (Information Retrieval and RAG, 25 Nov, PDF page 7): even if all documents fit, a model has a limited attention span, so the information should be filtered first to what helps most. Expert A is "feed it everything", Expert B is "filter first". Pilot 1 showed the problem: asked about the view, Expert A also reported noise and staff.
3. The build is the standard one from the same lecture (PDF pages 26 and 28): embed the question and the documents, take the most similar ones, put them in the prompt.
4. Notebook 5 asks what happens when the knowledge gets worse (half of the sources, or sources with noise). Expert A is the noisy case: 10 reviews, of which 2 to 5 sentences matter.
5. Retrieval needs no output format from the model. Draft 2 had a chain-of-thought Expert B with four steps and a tag. In pilot 1 it kept that format in 0 of 8 conversations. Draft 2 already said what to do then: fewer steps. Three replacements were tried in pilot 2 (`pilot/pilot_v2.py`): steps in two model calls, retrieval, and Qwen3's thinking mode. Retrieval was the only one that made the Expert cheaper than Expert A (about half the prompt, fewer new tokens), and its replies were not clearly worse. Three dialogues cannot rank the methods. The other reasons here carry the choice.
6. We can check the retrieval on its own, without a language model. On the 60 dialogues of the full run, the 10 closest sentences hold 81% of the sentences the dataset marks as relevant. All of them are found in 33 of 60 dialogues, none in 2 (measured 4 Dec, same dialogues and encoder as the run).

**What we expect** (written down now, because the assignment asks us to reflect if the results differ):
- B stays on the topic more often than A, because the other topics are not in its prompt.
- B is cheaper: its prompt is about half as long (583 to 831 tokens against 1,199 to 1,469 in pilot 3, both with the quoted dialogue).
- B is worse where the retrieval misses the relevant sentences. In pilot 3 this happened in one of six dialogues (0 of 5 sentences found). B's answer was then thinner: it only said that the place is in the city centre. So B should do better on average and worse in its bad cases, and the share of relevant sentences found should explain which is which.
- The number of messages is about the same for both.

**Other options.**
- Chain-of-thought with tags (draft 2). Format not kept by the 1.7B model, see reason 5.
- Qwen3 thinking mode for Expert B. One switch, and the reasoning is cut off by the tokenizer, so no format problem. In pilot 2 it wrote 475 tokens per conversation on average against 186 for Expert A (three dialogues), and its replies were not better. A good second choice. The code for it is in `pilot/pilot_v2.py`.
- A few-shot Expert (Notebook 4). It needs hand-picked examples, which is one more choice to defend.
- A LoRA Expert (Notebook 2). The Notebook 2 adapter was trained on dialogues without reviews in the input, so it does not fit an Expert that reads reviews. A new adapter costs hours of GPU, and train contains val (measured).
- Tree of Thoughts (Notebook 4). About 30 model calls per dialogue there. Too slow for 120 conversations.

**Would change it:** if the group prefers a prompting-only pair (the assignment says "consider using different fine-tuning or prompting approaches"). Then thinking mode is the fallback. The file format stays the same.

**The sentence encoder.** `sentence-transformers/all-MiniLM-L6-v2`. Its model card (opened 4 Dec) says it is meant for information retrieval and sentence similarity, gives vectors of 384 numbers, and cuts text off after 256 word pieces. Our longest review sentence has 62 (measured), so nothing is cut off. It is small enough for a CPU. The library is the one Notebook 5 installs for cosine similarity between sentences. The model is our pick, it is not named in the course material.

## 4. Model and settings

**Chosen.**
- Both agents: Qwen3-1.7B, thinking mode off (`enable_thinking=False`), temperature 0.7, top-p 0.8, top-k 20.
- Token limit per message: 300 for both agents (our setting). The longest message in the pilot 3 runs had 153 tokens.
- Sentence encoder for Expert B: `sentence-transformers/all-MiniLM-L6-v2`, 10 sentences (our setting).
- Seed 3407, as in the notebooks. Before each conversation the seed is set to 3407 plus the dialogue id, the same for Expert A and Expert B, and saved with the conversation. So one conversation can be made again without the ones before it (asked for by Dan's session, 4 Dec).
- Judge: Qwen2.5-3B-Instruct with greedy decoding.

**Why.**
1. Qwen3-1.7B is the model of all four notebooks. Thinking is off there too, because it is slow.
2. Both agents use the same model, so they differ only in prompt and knowledge.
3. The sampling values are the ones the Qwen3 model card gives for non-thinking mode (checked). The Prompting lecture says to check the model card for this (PDF page 48).
4. The judge is a different model from the agents. The Evaluation lecture (13 Nov, PDF page 49) warns that LLM judges lean towards their own kind of text. In the paper behind it, the judges agree less with people on machine text than on human text (Bavaresco et al. 2025, section 4, checked). Qwen2.5-3B is also a notebook model, so we need no permission for it (TA question 2 asks anyway).
5. The judge decodes greedily so its scores are the same on every run, like the evaluators in Notebook 4.

**Other options.** Qwen2.5-3B for the agents: the pilot can show if it is needed. Greedy decoding for the agents: the model card gives sampling values for this mode and warns against greedy decoding in thinking mode, so we follow the card. With sampling we fix the seed and save every conversation, so the numbers in the notebook are the ones we analysed.

## 5. How a conversation stops

**Chosen.**
- The Beginner ends the conversation by writing the reply for the user inside `<answer>` and `</answer>`.
- After every Beginner message, code looks for a complete tag. If it is there, the conversation stops and the text inside is the final reply.
- Cap (our setting): 7 messages. The Beginner writes the odd messages, so the last one is its. That message gets an extra line: "This is your last message. Write the reply for the user now". A conversation that needed this is marked "stopped by cap".
- An `<answer>` from the Expert is cut out and counted as a format problem. Writing the reply is not its job.

**Why.**
1. The assignment asks for a stopping mechanism and for a turn that can be sent to the user. The tag gives both.
2. Notebook 4 does the same with `<answer>` and `<output>` tags.
3. Code decides whether the conversation is over, not a model. So it always ends, and we can count how it ended.
4. It worked in the pilots: 15 of 17 conversations ended by the tag in pilot 1, and all 12 in pilot 3.

**Other options.** A fixed number of turns: then the turn count is the same everywhere and measures nothing. A plain text marker like "FINAL ANSWER:": it works too, but Notebook 4 already uses tags and they are easier to cut out. A third model as referee: more calls, and LLMs are not reliable at checking output. Kambhampati et al. 2024 (section 2.2, checked) show this for plans. That it also holds for a referee in our conversations is our own step.

## 6. Which dialogues, and how many

**Chosen.** 60 dialogues from the test split (our setting): 30 hotel, 30 restaurant, drawn at random with seed 3407 from the 1,762 usable ones. Each is run with Expert A and with Expert B. That gives 120 conversations.

**Why.** It is at least 50 under both readings of the assignment (TA question 3). Test split, because train contains val (measured). Half hotel and half restaurant, because the pool is 74% hotel (1,307 of 1,762, measured). 60 and not 50, so a few failures do not push us under 50.

**Other option.** The first 50 of train, as the notebooks do. Not random, and it is the split a fine-tuned model would have seen.

## 7. Counted metrics

Per conversation:
- number of messages until it stopped,
- tokens the models wrote, in total and per agent (counted with the model's tokenizer). Message 1 is fixed text and counts 0,
- tokens in the Expert's prompt, because that is where A and B differ in cost,
- for Expert B: the share of the dataset's relevant sentences that were among its 10 sentences,
- how it stopped (answer tag or cap),
- seconds (only as information, it depends on the hardware).

Reported per Expert version as mean and median, in one table and one figure. A and B run on the same dialogues, so we also report the difference per dialogue.

Only if there is time: ROUGE-L and BERTScore of the final reply against the dataset's reference answer, with the functions from Notebook 3.

**Course link.** The Evaluation lecture (13 Nov, PDF pages 5 and 6) names task success rate and dialogue efficiency as the metrics for task-oriented dialogue, and counts turns in its example. Efficiency measured as length in turns is also in Jurafsky and Martin, appendix "Frame-Based Dialogue Systems", section on evaluating task-based dialogue (checked), and in Deriu et al. 2021, section 3.4 (checked in the arXiv copy). Counting tokens is our own extension of "length".

## 8. The LLM judge

**Chosen.** Four questions about the final reply. The first three are the criteria of the dataset paper's human evaluation, in our words:

| Criterion | Scale | Meaning |
| --- | --- | --- |
| Appropriateness | 1 to 5 | The reply is fluent and fits naturally after the user's last message |
| Aspect accuracy | 1 to 5 | The reply gives relevant and useful information about the thing the user asked about |
| Sentiment accuracy | 1 to 5 | The share of positive and negative opinion in the reply matches the reviews |
| Request fulfilled | yes or no | The reply answers what the user asked, and what it says agrees with the reviews |

The judge sees the dialogue with the user, the review sentences the dataset marks as relevant, and the final reply. It is not told which Expert the reply came from. One criterion per call. The answer comes as JSON inside `<JSON>` tags, as in Notebook 3. If it cannot be read we ask once more: the judge decodes greedily, so the same call would give the same answer, and the second try therefore shows the judge its own answer and says that it could not be read. After that it counts as missing. The appropriateness question asks if the reply fits "as a turn of the service that speaks to the user" (added 4 Dec, because the pilot replies read like a report on the reviews).

**Why.**
1. Notebook 3's judge gives one "coherence" score from the user input and the reply. The assignment also wants "how often the request was fulfilled", and that cannot be judged without the reviews.
2. These criteria were made for exactly this task and come with definitions (Zhao et al. 2023, checked).
3. A 1 to 5 scale, because we rate the same conversations by hand and nobody can rate "0.73".
4. One criterion per call keeps each prompt short for a small model.
5. The judge does not reason step by step first. The Evaluation lecture reports that chain-of-thought did not reliably improve agreement with people (PDF page 52). The paper behind that slide says the same (Bavaresco et al. 2025, appendix H, checked).

**Other options.** Notebook 3's coherence judge unchanged: it does not answer the fulfilment question. All criteria in one call: fewer calls, but small models mix the scores up.

## 9. Human rating and agreement

**Chosen.**
- All three of us rate the same 30 conversations: 15 dialogues, each with Expert A and Expert B (our setting).
- We pick them after the judge has scored everything: the 10 dialogues where the judge's scores for A and B differ most, and 5 at random from the rest. "Differ most" is counted like this (our setting, in `08_human_eval.py`): the differences of the three 1 to 5 scores are added up, and a different answer to "request fulfilled" adds 4, as much as a score going from 5 to 1.
- The order is shuffled and the sheet does not say which Expert it was.
- Same four criteria and scales as the judge.
- Agreement on yes/no: Cohen's kappa for each pair of raters, and for our majority vote against the judge. Agreement on 1 to 5: Spearman correlation for each pair of raters, and for our mean score against the judge.

**Why.**
1. The assignment wants the choice of the manual set to follow from the judge's findings, for example to check that an improvement "stems from the right reasons". The dialogues where the judge sees the biggest difference are where its verdict matters most. The random ones show whether it also holds elsewhere.
2. Cohen's kappa is in the Evaluation lecture (13 Nov, PDF page 19). Spearman is what Notebook 3 uses to compare metrics (Q7).
3. One rating per conversation on a 1 to 5 scale is the per-dialogue Likert option from the same lecture (pages 15 and 16). The rating guide follows its advice: clear questions, examples, the same scales, and a test round first (page 21).

**Other options.** Fleiss' kappa for three raters at once (also in the Evaluation lecture): can be added. Pairwise "which reply is better" ratings: more work for us.

## 10. How the notebook is put together

- Both agents are one small `Agent` class, and one `run_conversation` function runs them. What differs between Expert A and Expert B sits in one config table.
- While we work, each notebook section is its own file in `notebook/sections/`: text as `.md`, code as `.py` with `# %%` between cells. `notebook/build_notebook.py` joins them into the one `.ipynb` we hand in. So two people never edit the same file.
- Results are saved in `results/`: `conversations.jsonl`, `judge_scores.csv`, `human_ratings.csv`.
- A switch at the top of the notebook, `USE_SAVED_RESULTS`. On: load the saved files (from the machine, or from our GitHub repo), the notebook runs in minutes. Off: generate everything again (waits for TA, question 4).
- It runs on Kaggle with a T4 GPU, like the course notebooks.

The format of one line of `conversations.jsonl` is in `notebook/README.md`, with the list of section files and their owners. `results/pilot/pilot3_conversations.jsonl` is a real file in that format.

## 11. What the pilots told us

Draft 2 listed six things only a pilot could settle. The answers, with where they come from:

| # | Question | Answer | Source |
| --- | --- | --- | --- |
| 1 | Do the agents keep their roles? | Not with the first prompts. With the final ones none of the 12 replies mentions the Expert, the chat or review numbers. Still weak: the replies read like a report on the reviews, the Beginner never asked a follow-up question, and in 2 of 12 it copied the Expert's answer word for word | pilot 1, pilot 3 |
| 2 | Does Expert B keep to the steps and the tag? | No, in 0 of 8 conversations. Expert B was rebuilt (section 3) | pilot 1 |
| 3 | Does the conversation end with the tag? | Yes: 15 of 17, then 12 of 12 | pilot 1, pilot 3 |
| 4 | How long does a conversation take? | About 24 seconds on a Kaggle T4. 120 conversations take under an hour | pilot 1 |
| 5 | How many tokens is the Expert's prompt? | 1,199 to 1,469 with all reviews and the quoted dialogue. 583 to 831 for Expert B | pilot 3 |
| 6 | Who writes the final reply? | The Beginner (section 1) | pilot 1 |

## 12. What we are not doing

- No fine-tuned Expert. Reasons in section 3. It goes under future work.
- No retrieval over the whole knowledge base. Expert B retrieves inside the reviews of the place the dialogue is about (section 2).
- No dialogues about two places at once, and no FAQ knowledge. It keeps the Expert's prompt simple.
- No results split by "reviews agree" against "reviews disagree" in the main plan. Only if there is time.

## 13. Where the choices come from

`docs/evidence.md` has one row per choice: the source, the page or cell, what it says, and when we checked it. Canvas files (lectures, notebooks, the assignment) come first, then the reading list. Left to confirm: the volume and pages of Deriu et al. on the publisher's page.
