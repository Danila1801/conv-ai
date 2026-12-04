# %% [markdown]
# ### 5.2 Counted metrics
#
# [Dan writes this text cell: what we count for every conversation, and why these things. Facts: notebook/notes/06_metrics.md, part 1]

# %%
import pandas as pd


def share_of_gold_found(record):
    """For Expert B: the share of the relevant review sentences that was among the sentences it got.
    Expert A gets all reviews, so there is nothing to count for it."""
    if record["retrieved_sentences"] is None:
        return None
    gold = record["gold_reviews"]
    return sum(sentence in record["retrieved_sentences"] for sentence in gold) / len(gold)


def conversation_metrics(record):
    """Everything we count for one conversation, as one row of a table."""
    tokens = {"beginner": 0, "expert": 0}
    for message in record["messages"]:
        tokens[message["agent"]] += message["new_tokens"]    # message 1 is fixed text, it has 0 new tokens
    return {
        "dialogue_id": record["dialogue_id"],
        "domain": record["domain"],
        "expert": record["expert_version"],
        "messages": record["n_messages"],
        "tokens": record["n_new_tokens"],
        "beginner_tokens": tokens["beginner"],
        "expert_tokens": tokens["expert"],
        "expert_prompt_tokens": record["expert_prompt_tokens"],
        "stopped_by_tag": record["stop_reason"] == "answer_tag",
        "format_problem": any(not message["format_ok"] for message in record["messages"]),
        "gold_found": share_of_gold_found(record),
        "seconds": record["seconds"],
    }


metrics = pd.DataFrame([conversation_metrics(record) for record in conversations])

# Two checks on the saved file: the tokens of the two agents add up to the total,
# and no conversation is in the file twice.
assert (metrics["beginner_tokens"] + metrics["expert_tokens"] == metrics["tokens"]).all()
assert not metrics.duplicated(["dialogue_id", "expert"]).any()
print(len(metrics), "conversations about", metrics["dialogue_id"].nunique(), "dialogues")
metrics.head(4)
