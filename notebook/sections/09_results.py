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

# %% [markdown]
# ### 6.2 What the judge says
#
# [Dan writes this text cell: how to read the judge's table and figure. Facts: notebook/notes/09_results.md, part 3]

# %%
# The judge's answers per Expert. For "fulfilled" the mean is the share of replies the judge said yes to.
judge_pairs = judge_scores.pivot(index="dialogue_id", columns="expert").dropna()    # only dialogues with all answers for both
print(len(judge_pairs), "dialogues with all answers of the judge for both Experts")

rows = []
for name in JUDGE_CRITERIA:
    a, b = judge_pairs[name]["A"], judge_pairs[name]["B"]
    rows.append({"question": name,
                 "A mean": a.mean(), "B mean": b.mean(),
                 "mean of B - A": (b - a).mean(),
                 "dialogues with B lower": (b < a).sum(),
                 "dialogues with B higher": (b > a).sum()})
judge_summary = pd.DataFrame(rows).set_index("question").round(2)
judge_summary

# %%
# Is Expert B judged worse where its 10 sentences did not hold all the relevant ones?
# We split the conversations with Expert B in two groups and take the judge's mean per group.
b_rows = metrics[metrics["expert"] == "B"].merge(judge_scores, on=["dialogue_id", "expert"])
b_rows["retrieval"] = "not all relevant sentences found"
b_rows.loc[b_rows["gold_found"] == 1, "retrieval"] = "all relevant sentences found"
by_retrieval = b_rows.groupby("retrieval")[list(JUDGE_CRITERIA)].mean().round(2)
by_retrieval["conversations"] = b_rows.groupby("retrieval").size()
by_retrieval

# %%
fig, axes = plt.subplots(1, 2, figsize=(11, 4.2), gridspec_kw={"width_ratios": [3, 1]})

# Left: the three scores. Right: the share of replies the judge calls fulfilled. Two parts, because the scales differ.
for ax, names, ticks, label in [(axes[0], SCORE_CRITERIA, [0, 1, 2, 3, 4, 5], "mean score of the judge (1 to 5)"),
                                (axes[1], YES_NO_CRITERIA, [0, 0.25, 0.5, 0.75, 1], "share of replies the judge says yes to")]:
    means = judge_summary.loc[names, ["A mean", "B mean"]]
    means.columns = ["Expert A", "Expert B"]
    means.plot.bar(ax=ax, color=[COLOR_A, COLOR_B], rot=0, legend=False)
    for bars in ax.containers:
        ax.bar_label(bars, fmt="%.2f")
    ax.set_yticks(ticks)
    ax.set_ylim(0, ticks[-1] * 1.3)    # room above the bars for the legend
    ax.set_xlabel("")
    ax.set_ylabel(label)
    ax.spines[["top", "right"]].set_visible(False)
axes[0].legend(loc="upper center", ncol=2, frameon=False)
axes[0].set_title("The judge's scores per Expert")
axes[1].set_title("Request fulfilled")
plt.tight_layout()
plt.show()

# %% [markdown]
# [Dan writes this text cell: what the judge's answers show, which Expert it prefers, and whether the retrieval explains it. Facts: notebook/notes/09_results.md, part 3]

# %% [markdown]
# ### 6.3 Do we agree with the judge?
#
# [Antonia writes this text cell: how we compare our ratings with each other and with the judge, and what the numbers mean. Facts: notebook/notes/09_results.md, part 4]

# %%
import urllib.error
import urllib.request

from scipy.stats import spearmanr
from sklearn.metrics import cohen_kappa_score

RATERS = ["antonia", "dan", "goktug"]
# Where our filled-in sheets can be downloaded from, if they are not on this machine.
SAVED_RATINGS_URL = "https://raw.githubusercontent.com/Danila1801/conv-ai/main/results/human/"


def load_ratings(name):
    """The filled-in sheet of one of us, with the item number as index. None if there is no file yet."""
    path = os.path.join(HUMAN_DIR, f"ratings_{name}.csv")
    if not os.path.exists(path):
        try:
            urllib.request.urlretrieve(SAVED_RATINGS_URL + f"ratings_{name}.csv", path)
        except urllib.error.URLError:
            return None
    table = pd.read_csv(path).set_index("item").sort_index()
    table["fulfilled"] = table["fulfilled"].astype(str).str.strip().str.lower().map({"yes": 1, "no": 0})
    # every row of the sheet has to be filled in with a value of the scale
    assert list(table.index) == [row["item"] for row in key_rows], name + ": the items differ from the sheet"
    assert table[SCORE_CRITERIA].isin([1, 2, 3, 4, 5]).all().all(), name + ": a score is missing or not 1 to 5"
    assert table["fulfilled"].isin([0, 1]).all(), name + ": 'fulfilled' is missing or not yes or no"
    return table[list(JUDGE_CRITERIA)]


ratings = {name: load_ratings(name) for name in RATERS}
missing = [name for name in RATERS if ratings[name] is None]
if missing:
    print("no ratings yet from:", missing)
else:
    key = pd.DataFrame(key_rows).set_index("item")
    # the judge's answers for the same conversations, in the order of the sheet
    ratings["judge"] = key.join(judge_scores.set_index(["dialogue_id", "expert"]), on=["dialogue_id", "expert"])[list(JUDGE_CRITERIA)]
    # our common answer: for a score the mean of the three of us, for yes or no the majority
    ratings["we"] = pd.concat([ratings[name] for name in RATERS]).groupby("item").mean()
    ratings["we"]["fulfilled"] = (ratings["we"]["fulfilled"] > 0.5).astype(int)

    rows = []
    for first, second in [("antonia", "dan"), ("antonia", "goktug"), ("dan", "goktug"), ("we", "judge")]:
        a, b = ratings[first], ratings[second]
        row = {"pair": first + " and " + second,
               "same answer, fulfilled": (a["fulfilled"] == b["fulfilled"]).mean(),
               "kappa, fulfilled": cohen_kappa_score(a["fulfilled"], b["fulfilled"])}
        for name in SCORE_CRITERIA:
            row["Spearman, " + name] = spearmanr(a[name], b[name])[0]
        rows.append(row)
    agreement = pd.DataFrame(rows).set_index("pair").round(2)
    print(agreement.to_string())

    # Do we and the judge see the same difference between the Experts, on the conversations we rated?
    our_view = ratings["we"].groupby(key["expert"]).mean()
    judge_view = ratings["judge"].groupby(key["expert"]).mean()
    experts_compared = pd.concat({"we": our_view, "judge": judge_view}, axis=1).round(2)
    print()
    print(experts_compared.to_string())

# %% [markdown]
# [Antonia writes this text cell: where we agree with the judge and where not, and what that means for the judge's results in 6.2. Facts: notebook/notes/09_results.md, part 4]
