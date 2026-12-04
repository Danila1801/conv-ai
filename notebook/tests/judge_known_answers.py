# %% [markdown]
# ## Does the judge tell a good reply from a bad one?
#
# Not part of the hand-in. For a few dialogues the judge gets three replies for which we know what it should say:
# the reference answer of the dataset (good), a reply about something else, and a reply that gives no information.
# If the judge scores these three alike, its scores for our agents mean little.

# %%
KNOWN_REPLIES = {
    "reference": None,    # filled in per dialogue with the reference answer of the dataset
    "off_topic": "We have several hotels and restaurants in the centre of town. Would you like me to book one for you?",
    "no_information": "I am sorry, I do not have any information about that.",
}
N_KNOWN_DIALOGUES = 6     # our setting: 6 dialogues x 3 replies x 4 questions = 72 calls of the judge

known_rows, seen = [], set()
for record in conversations:
    if record["dialogue_id"] in seen or len(seen) == N_KNOWN_DIALOGUES:
        continue
    seen.add(record["dialogue_id"])
    for kind, reply in KNOWN_REPLIES.items():
        changed = dict(record, final_reply=reply or record["reference_response"])    # same dialogue, another reply
        for criterion in JUDGE_CRITERIA:
            score, explanation, tries = judge_reply(changed, criterion)
            known_rows.append({"dialogue_id": record["dialogue_id"], "reply": kind, "criterion": criterion,
                               "score": score, "explanation": explanation, "tries": tries})

known = pd.DataFrame(known_rows)
known.to_csv(os.path.join(RESULTS_DIR, "judge_known_answers.csv"), index=False)
print("mean score of the judge per kind of reply (fulfilled: share of yes)")
print(known.pivot_table(index="reply", columns="criterion", values="score", aggfunc="mean").round(2).to_string())
print(known["score"].isna().sum(), "of", len(known), "answers could not be read")

# %%
# How much GPU memory the judge needed. The final notebook loads three models in one session, so we want to know.
import torch

for number in range(torch.cuda.device_count()):
    print(f"GPU {number}: at most {torch.cuda.max_memory_allocated(number) / 1e9:.1f} GB in use")
