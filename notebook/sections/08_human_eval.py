# %% [markdown]
# ### 5.4 Our own ratings
#
# [Antonia writes this text cell: which conversations we rate ourselves, and why these. Facts: notebook/notes/08_human_eval.md, part 1]

# %%
import random

N_RATED_BY_DIFFERENCE = 10    # our setting: the dialogues where the judge sees the biggest difference between the Experts
N_RATED_AT_RANDOM = 5         # our setting: dialogues drawn at random from the rest
SCORE_CRITERIA = [name for name in JUDGE_CRITERIA if name not in YES_NO_CRITERIA]

# One row per dialogue, with the judge's answers for Expert A and for Expert B next to each other.
judged = judge_scores.pivot(index="dialogue_id", columns="expert").dropna()    # only if the judge answered everything

# How far apart the two conversations of a dialogue are for the judge: we add up the differences of the
# three scores. A different answer to "fulfilled" counts 4, as much as a score that goes from 5 to 1.
difference = 4 * (judged["fulfilled"]["A"] - judged["fulfilled"]["B"]).abs()
for name in SCORE_CRITERIA:
    difference = difference + (judged[name]["A"] - judged[name]["B"]).abs()
ranking = pd.DataFrame({"difference": difference}).reset_index()
ranking = ranking.sort_values(["difference", "dialogue_id"], ascending=[False, True])    # equal differences: lower id first

most_different = list(ranking["dialogue_id"][:N_RATED_BY_DIFFERENCE])
rest = sorted(set(ranking["dialogue_id"]) - set(most_different))
at_random = sorted(random.Random(SEED).sample(rest, min(N_RATED_AT_RANDOM, len(rest))))
RATED_DIALOGUES = most_different + at_random
print(len(judged), "dialogues with all answers of the judge for both Experts")
print("biggest difference for the judge:", most_different)
print("at random from the rest:", at_random)

# %% [markdown]
# [Antonia writes this text cell: how we rate (the sheet, the four questions, that we do not see which Expert it was). Facts: notebook/notes/08_human_eval.md, part 2]

# %%
# The sheet has the two conversations of every chosen dialogue, in a shuffled order.
# It does not say which Expert was used. That is only in the key, which we do not open before we have rated.
items = [(dialogue_id, expert) for dialogue_id in RATED_DIALOGUES for expert in ["A", "B"]]
random.Random(SEED).shuffle(items)

record_of = {(record["dialogue_id"], record["expert_version"]): record for record in conversations}
sheet_rows, key_rows = [], []
for number, (dialogue_id, expert) in enumerate(items, start=1):
    record = record_of[(dialogue_id, expert)]
    sheet_rows.append({"item": number,
                       "dialogue": format_history(record["history"]),
                       "review_sentences": "\n".join(record["gold_reviews"]),
                       "reply": record["final_reply"],
                       "appropriateness": "", "aspect_accuracy": "", "sentiment_accuracy": "", "fulfilled": "",
                       "comment": ""})
    key_rows.append({"item": number, "dialogue_id": dialogue_id, "expert": expert})

HUMAN_DIR = os.path.join(RESULTS_DIR, "human")
SHEET_PATH = os.path.join(HUMAN_DIR, "rating_sheet.csv")
KEY_PATH = os.path.join(HUMAN_DIR, "rating_key.csv")
os.makedirs(HUMAN_DIR, exist_ok=True)
if os.path.exists(KEY_PATH):
    # The sheet was made before. It must be the same choice, or our ratings would belong to other conversations.
    assert pd.read_csv(KEY_PATH).to_dict("records") == key_rows, "the choice differs from the saved key in " + KEY_PATH
    print("same", len(key_rows), "conversations as in", KEY_PATH)
else:
    pd.DataFrame(sheet_rows).to_csv(SHEET_PATH, index=False)
    pd.DataFrame(key_rows).to_csv(KEY_PATH, index=False)
    print("wrote", SHEET_PATH, "and", KEY_PATH, "with", len(key_rows), "conversations")
