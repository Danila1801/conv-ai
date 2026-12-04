# %% [markdown]
# ## 4. Methodology
#
# _Text to write (Goktug): the two roles, who sees what, who writes the final reply and why. Notes: `notebook/notes/04_methodology.md`._

# %% [markdown]
# ### 4.1 The Beginner
#
# _Text to write (Goktug): what the Beginner knows, its two options after an Expert answer, why the prompt has an example and why it says who reads each message._

# %%
BEGINNER_PROMPT = """You are the Beginner, a new assistant at a booking service for hotels and restaurants.
A user asked something that you cannot answer, because you have not read the customer reviews.
So you sent your dialogue with the user to the Expert, a colleague who has read the reviews of the place, and asked what the reviews say.
Every message you get from now on is written by the Expert. Every message you write is read by the Expert. The user does not see this chat.
Never invent facts about the place.

When the Expert has answered, do one of two things:
- If the answer covers the user's last message, write the reply for the user between <answer> and </answer>. Write it the way our service would say it to the user. Use only what the Expert told you. Do not mention the Expert, this chat or review numbers. One to three sentences.
- If the answer does not cover the user's last message, ask the Expert one short follow-up question.

Example, about another place. The user's last message was "Is the breakfast good?"
The Expert wrote: Most reviewers liked the breakfast and called it fresh. One reviewer found the choice too small.
A good reply: <answer>Most guests enjoyed the breakfast at the Rose Inn and found it fresh, although one reviewer felt the choice was small.</answer>"""

# Message 1 is always this text, with the dialogue filled in by code. The assignment allows the Beginner
# to simply quote the history. A fixed message also means that Expert A and Expert B get exactly the same question.
FIRST_MESSAGE = """Here is my dialogue with the user:
{quoted}

The user's last message: "{last_user_message}"

What do the reviews say about this?"""

# Added to every Expert message the Beginner gets. In the pilots the Beginner sometimes just
# repeated the Expert's message. A reminder right before it writes makes the two options clear.
BEGINNER_REMINDER = ("(If this covers the user's last message, write the reply for the user between <answer> and </answer>. "
                     "If not, ask the Expert one short follow-up question. Do not repeat the Expert's message.)")

# %% [markdown]
# ### 4.2 The Expert, in two versions
#
# _Text to write (Goktug): what both versions share, the one thing that differs, what we expect and why. Notes: `notebook/notes/04_methodology.md`._

# %%
EXPERT_PROMPT = """You are the Expert, an experienced assistant at a booking service. You know the customer reviews of {name}.
The Beginner, a new colleague, chats with you because a user asked something about {name}.
Every message you get is written by the Beginner. Every message you write is read by the Beginner. The user does not see this chat.

{knowledge_title}
{knowledge}

Answer the Beginner's question about the user's last message, using only these reviews. Say what the reviewers think about the thing the user asks about, and leave other topics out. If their opinions differ, say so. If the reviews do not mention it, say that. Do not give review numbers and do not ask questions back. Two or three sentences."""

# Everything that differs between the two Expert versions is in this table.
#   A: all reviews of the place are in the prompt.
#   B: only the review sentences closest to the user's last message are in the prompt (retrieval).
EXPERT_CONFIG = {
    "A": {"knowledge": "all reviews"},
    "B": {"knowledge": "closest sentences"},
}

_encoder = None


def closest_sentences(query, reviews, k):
    """Retrieval for Expert B: the k review sentences closest in meaning to the query, in their original order.
    `reviews` is a list of reviews, each a list of sentences."""
    global _encoder
    if _encoder is None:
        from sentence_transformers import SentenceTransformer
        _encoder = SentenceTransformer(EMBEDDING_MODEL)
    sentences = [sentence for review in reviews for sentence in review]
    vectors = _encoder.encode([query] + sentences, normalize_embeddings=True)
    scores = vectors[1:] @ vectors[0]                  # cosine similarity, because the vectors have length 1
    best = sorted(sorted(range(len(sentences)), key=lambda i: -scores[i])[:k])
    return [sentences[i] for i in best]


def expert_knowledge(expert_version, entity_name, reviews, last_user_message):
    """The part of the Expert's prompt that holds the reviews. Returns a title, the text,
    and for Expert B the list of sentences it got (kept for the evaluation)."""
    if EXPERT_CONFIG[expert_version]["knowledge"] == "all reviews":
        # One review per line, without numbers. With "Review 1:" labels the Expert quoted the numbers in the pilot.
        # Both versions now get plain lines that start with "-", so only the amount of text differs.
        text = "\n".join("- " + " ".join(review) for review in reviews)
        return f"All {len(reviews)} customer reviews of {entity_name}, one per line:", text, None
    sentences = closest_sentences(last_user_message, reviews, TOP_K_SENTENCES)
    title = f"The {len(sentences)} review sentences of {entity_name} that are closest to the user's last message:"
    return title, "\n".join("- " + sentence for sentence in sentences), sentences


# %% [markdown]
# ### 4.3 One conversation, and how it stops
#
# _Text to write (Goktug): the turn taking, why message 1 is fixed text, the answer tag, the cap, what counts as a format problem._

# %%
ANSWER_TAG = re.compile(r"<answer>(.*?)</answer>", re.DOTALL)


class Agent:
    """An agent keeps its own view of the chat: what it wrote is "assistant", what it gets is "user".
    The Beginner and the Expert are both an Agent. They differ in the system prompt."""

    def __init__(self, name, system_prompt, max_new_tokens):
        self.name = name
        self.max_new_tokens = max_new_tokens
        self.view = [{"role": "system", "content": system_prompt}]

    def hear(self, text):
        self.view.append({"role": "user", "content": text})

    def speak(self):
        start = time.time()
        text, new_tokens, prompt_tokens = generate(self.view, self.max_new_tokens)
        self.view.append({"role": "assistant", "content": text})
        return text, new_tokens, prompt_tokens, round(time.time() - start, 2)


def run_conversation(history, entity_name, reviews, expert_version):
    """One conversation between the Beginner and one version of the Expert about one user request.
    Returns a dictionary with all messages, the final reply and how the conversation stopped."""
    quoted = format_history(history)
    last_user_message = history[-1]["text"]
    title, knowledge, retrieved_sentences = expert_knowledge(expert_version, entity_name, reviews, last_user_message)

    beginner = Agent("beginner", BEGINNER_PROMPT, BEGINNER_MAX_NEW_TOKENS)
    expert = Agent("expert", EXPERT_PROMPT.format(name=entity_name, knowledge_title=title, knowledge=knowledge),
                   EXPERT_MAX_NEW_TOKENS)

    # Message 1: the Beginner quotes the dialogue and asks. Code writes it, so the quote is exact.
    first_message = FIRST_MESSAGE.format(quoted=quoted, last_user_message=last_user_message)
    beginner.hear(f"Dialogue between the user and our booking service so far:\n{quoted}\n\n"
                  f"The user's last message, which needs a reply: \"{last_user_message}\"")
    beginner.view.append({"role": "assistant", "content": first_message})     # the Beginner remembers what it sent
    expert.hear(f"Beginner: {first_message}")
    messages = [{"n": 1, "agent": "beginner", "text": first_message, "new_tokens": 0, "seconds": 0.0, "format_ok": True}]

    final_reply, stop_reason, expert_prompt_tokens = "", None, 0
    while stop_reason is None:
        n = len(messages) + 1
        speaker = expert if n % 2 == 0 else beginner          # the Expert writes the even messages
        is_last_allowed = n == MAX_MESSAGES
        if is_last_allowed:
            speaker.view[-1]["content"] += ("\n\nThis is your last message. Write the reply for the user now, "
                                            "between <answer> and </answer>.")
        text, new_tokens, prompt_tokens, seconds = speaker.speak()
        if speaker is expert:
            expert_prompt_tokens = max(expert_prompt_tokens, prompt_tokens)

        answer = ANSWER_TAG.search(text)
        format_ok, visible = True, text
        if answer and speaker is expert:
            # writing the reply is the Beginner's job: an answer from the Expert does not count and is cut out
            visible, format_ok = ANSWER_TAG.sub("", text).strip(), False

        messages.append({"n": n, "agent": speaker.name, "text": visible,
                         "new_tokens": new_tokens, "seconds": seconds, "format_ok": format_ok})

        if answer and speaker is beginner:
            final_reply = answer.group(1).strip()
            stop_reason = "cap" if is_last_allowed else "answer_tag"
        elif is_last_allowed:
            # still no tag in the last message: the whole message is taken as the reply
            final_reply = text.replace("<answer>", "").replace("</answer>", "").strip()
            messages[-1]["format_ok"], stop_reason = False, "cap"
        elif speaker is beginner:
            expert.hear(f"Beginner: {visible}")
        else:
            beginner.hear(f"Expert: {visible}\n\n{BEGINNER_REMINDER}")

    return {
        "expert_version": expert_version,
        "final_writer": "beginner",
        "config": {"model": MODEL_NAME, "seed": SEED, "temperature": TEMPERATURE, "top_p": TOP_P, "top_k": TOP_K,
                   "max_messages": MAX_MESSAGES, "beginner_max_new_tokens": BEGINNER_MAX_NEW_TOKENS,
                   "expert_max_new_tokens": EXPERT_MAX_NEW_TOKENS, "knowledge": EXPERT_CONFIG[expert_version]["knowledge"],
                   "top_k_sentences": TOP_K_SENTENCES if retrieved_sentences is not None else None},
        "retrieved_sentences": retrieved_sentences,       # None for Expert A, which gets all reviews
        "messages": messages,
        "final_reply": final_reply,
        "stop_reason": stop_reason,
        "n_messages": len(messages),
        "n_new_tokens": sum(m["new_tokens"] for m in messages),
        "seconds": round(sum(m["seconds"] for m in messages), 2),
        "expert_prompt_tokens": expert_prompt_tokens,
    }


def print_conversation(record):
    """Print one saved conversation so that a person can read it."""
    print("=" * 100)
    print(f"dialogue {record['dialogue_id']} | {record['domain']} | {record['entity_name']} | Expert {record['expert_version']}")
    print("USER ASKED:", record["history"][-1]["text"])
    for m in record["messages"]:
        flag = "" if m["format_ok"] else "   [FORMAT PROBLEM]"
        print(f"\n--- message {m['n']}, {m['agent']}, {m['new_tokens']} tokens{flag}")
        # message 1 is the quoted dialogue, which is long: only its last two lines are printed
        print("(the dialogue with the user) ... " + " ".join(m["text"].split("\n\n")[-2:]) if m["n"] == 1 else m["text"])
    print(f"\nFINAL REPLY ({record['stop_reason']}):", record["final_reply"])
    print("REFERENCE ANSWER:", record["reference_response"])
    print("RELEVANT REVIEW SENTENCES:", record["gold_reviews"])
