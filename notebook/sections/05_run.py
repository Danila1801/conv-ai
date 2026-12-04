# %% [markdown]
# ## 5. Experimental setup
#
# ### 5.1 Running the conversations
#
# _Text to write (Goktug): 60 dialogues, each with Expert A and Expert B, so 120 conversations. What is saved per conversation and why we save it. Notes: `notebook/notes/05_run.md`._

# %%
CONVERSATIONS_PATH = os.path.join(RESULTS_DIR, "conversations.jsonl")
# Where our saved conversations can be downloaded from, if the file is not on this machine.
SAVED_RESULTS_URL = "https://raw.githubusercontent.com/Danila1801/conv-ai/main/results/conversations.jsonl"


def load_conversations(path):
    """Read the saved conversations: one JSON object per line."""
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def run_all_conversations(dialogue_ids, path):
    """Run every dialogue with every Expert version and add each conversation to the file.
    A conversation that is already in the file is not run again, so a run that was stopped can go on."""
    done = {(r["dialogue_id"], r["expert_version"]) for r in load_conversations(path)} if os.path.exists(path) else set()
    for dialogue_id in dialogue_ids:
        label, history = labels[dialogue_id], logs[dialogue_id]
        place = label["knowledge"][0]                       # all knowledge of a usable dialogue is about one place
        entity_name, reviews = review_sentences(place["domain"], place["entity_id"])
        for expert_version in EXPERT_CONFIG:
            if (dialogue_id, expert_version) in done:
                continue
            # The same seed for both Experts of a dialogue: the pair differs only in the Expert.
            conversation_seed = SEED + dialogue_id
            set_seed(conversation_seed)
            record = run_conversation(history, entity_name, reviews, expert_version)
            record["config"]["conversation_seed"] = conversation_seed
            # what the evaluation needs next to the conversation itself
            record.update({"dialogue_id": dialogue_id, "domain": place["domain"], "entity_id": str(place["entity_id"]),
                           "entity_name": entity_name, "history": history,
                           "gold_reviews": gold_review_sentences(label), "reference_response": label["response"]})
            with open(path, "a", encoding="utf-8") as f:
                f.write(json.dumps(record) + "\n")
            print(f"dialogue {dialogue_id}, Expert {expert_version}: {record['n_messages']} messages, "
                  f"{record['n_new_tokens']} tokens, {record['seconds']} s, stopped by {record['stop_reason']}", flush=True)


if not USE_SAVED_RESULTS:
    run_all_conversations(DIALOGUE_IDS, CONVERSATIONS_PATH)
elif not os.path.exists(CONVERSATIONS_PATH):
    import urllib.request
    urllib.request.urlretrieve(SAVED_RESULTS_URL, CONVERSATIONS_PATH)

conversations = load_conversations(CONVERSATIONS_PATH)
print(len(conversations), "conversations,", len({r["dialogue_id"] for r in conversations}), "dialogues")

# %% [markdown]
# _Text to write (Goktug): one dialogue with both Experts as an example, and what to look at in it._

# %%
for record in conversations[:2]:
    print_conversation(record)
