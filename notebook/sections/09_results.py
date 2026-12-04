# %% [markdown]
# ## 6. Results
#
# ### 6.1 Counted metrics
#
# [Dan writes this text cell: how to read the table below. Facts: notebook/notes/09_results.md, part 1]

# %%
# One row per dialogue, with its Expert A and its Expert B conversation next to each other.
# Both ran on the same dialogue with the same seed, so a difference in a row comes from the Expert.
pairs = metrics.pivot(index="dialogue_id", columns="expert")
pairs = pairs[pairs["tokens"].notna().all(axis=1)]    # only dialogues that have both conversations
print(len(pairs), "dialogues with both Experts")

COUNTED = ["messages", "tokens", "beginner_tokens", "expert_tokens", "expert_prompt_tokens", "seconds"]
rows = []
for name in COUNTED:
    a, b = pairs[name]["A"], pairs[name]["B"]
    rows.append({"metric": name,
                 "A mean": a.mean(), "A median": a.median(),
                 "B mean": b.mean(), "B median": b.median(),
                 "mean of B - A": (b - a).mean(),
                 "dialogues with B lower": (b < a).sum(),
                 "dialogues with B higher": (b > a).sum()})
summary = pd.DataFrame(rows).set_index("metric").round(1)
summary

# %%
# How the conversations stopped, and in how many a message broke the format.
stops = metrics.groupby("expert").agg(conversations=("dialogue_id", "count"),
                                      stopped_by_tag=("stopped_by_tag", "sum"),
                                      format_problem=("format_problem", "sum"))
stops["stopped_by_cap"] = stops["conversations"] - stops["stopped_by_tag"]
stops

# %%
# Expert B gets only the review sentences closest to the user's last message.
# How many of the sentences that the dataset marks as relevant were among them?
found = metrics.loc[metrics["expert"] == "B", "gold_found"]
print(f"Expert B got {found.mean():.0%} of the relevant review sentences, on average over the dialogues.")
print(f"It got all of them in {(found == 1).sum()} of {len(found)} dialogues and none of them in {(found == 0).sum()}.")

# %%
import matplotlib.pyplot as plt

COLOR_A, COLOR_B = "#257de0", "#008a17"    # blue for Expert A, green for Expert B

fig, axes = plt.subplots(1, 3, figsize=(13, 4.2))

# Left and middle: one dot per dialogue. A dot under the dashed line means Expert B needed less than Expert A.
for ax, name, title in [(axes[0], "tokens", "Tokens written in a conversation"),
                        (axes[1], "expert_prompt_tokens", "Tokens in the Expert's prompt")]:
    a, b = pairs[name]["A"], pairs[name]["B"]
    top = max(a.max(), b.max()) * 1.08
    ax.plot([0, top], [0, top], color="gray", linewidth=1, linestyle="--", label="A and B equal")
    ax.scatter(a, b, s=40, color="#333333", alpha=0.6, label="one dialogue")
    ax.legend(loc="upper left", frameon=False)
    ax.set_xlim(0, top)
    ax.set_ylim(0, top)
    ax.set_xlabel("with Expert A")
    ax.set_ylabel("with Expert B")
    ax.set_title(title)

# Right: how many messages a conversation had. The Beginner ends it, so only 3, 5 or 7 messages are possible.
counts = metrics.groupby(["messages", "expert"]).size().unstack(fill_value=0)
counts = counts.reindex(range(3, MAX_MESSAGES + 1, 2), fill_value=0)
counts.columns = ["Expert " + version for version in counts.columns]
counts.plot.bar(ax=axes[2], color=[COLOR_A, COLOR_B], rot=0)
for bars in axes[2].containers:
    axes[2].bar_label(bars)    # the number on top of each bar
axes[2].set_xlabel("messages until the conversation stopped")
axes[2].set_ylabel("conversations")
axes[2].set_title("Length of a conversation")

for ax in axes:
    ax.spines[["top", "right"]].set_visible(False)
plt.tight_layout()
plt.show()

# %% [markdown]
# [Dan writes this text cell: what the counted metrics show, and whether it is what we expected. Facts: notebook/notes/09_results.md, part 2]
