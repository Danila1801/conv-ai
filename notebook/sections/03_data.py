# %% [markdown]
# [Dan writes this text cell: the data. Facts for it are in notebook/notes/03_data.md, part 1]

# %%
import json
import os
import random
import statistics
import subprocess

# The same data repository as in the course notebooks.
DATA_REPO = "https://github.com/lkra/dstc11-track5.git"
# On Kaggle the clone goes to the working folder, on a laptop to data/ (git ignores that folder).
ON_KAGGLE = os.path.exists("/kaggle/working")
DATA_ROOT = "/kaggle/working/dstc11-track5" if ON_KAGGLE else os.path.join("data", "dstc11-track5")
DATA_DIR = os.path.join(DATA_ROOT, "data")

if not os.path.exists(DATA_DIR):
    # depth 1: we only need the files, not the history of the repository
    subprocess.run(["git", "clone", "--depth", "1", DATA_REPO, DATA_ROOT], check=True)

# Test split only. In this repository the train split also contains the validation dialogues.
with open(os.path.join(DATA_DIR, "test", "logs.json"), encoding="utf-8") as f:
    logs = json.load(f)              # logs[i]: the dialogue with the user, a list of turns
with open(os.path.join(DATA_DIR, "test", "labels.json"), encoding="utf-8") as f:
    labels = json.load(f)            # labels[i]: reference answer and relevant knowledge of dialogue i
with open(os.path.join(DATA_DIR, "knowledge.json"), encoding="utf-8") as f:
    knowledge_base = json.load(f)    # all reviews and FAQs, per domain and place

print(len(logs), "dialogues in the test split")
print(sum(bool(label.get("target")) for label in labels), "of them end in a question that needs the knowledge base")

# %% [markdown]
# [Dan writes this text cell: which dialogues we can use, and why. Facts: notebook/notes/03_data.md, part 2]

# %%
def is_usable(label):
    """A dialogue is usable if it ends in a question with a reference answer,
    its knowledge is reviews only (no FAQ), and it is about one hotel or restaurant."""
    if not label.get("target"):
        return False
    knowledge = label["knowledge"]
    if any(k.get("doc_type", "review") != "review" for k in knowledge):
        return False
    return len({(k["domain"], str(k["entity_id"])) for k in knowledge}) == 1


# The usable dialogues per domain. A dialogue's id is its position in logs and labels.
usable = {"hotel": [], "restaurant": []}
for i, label in enumerate(labels):
    if is_usable(label):
        domain = label["knowledge"][0]["domain"]
        if domain in usable:
            usable[domain].append(i)

print("usable:", len(usable["hotel"]), "hotel and", len(usable["restaurant"]), "restaurant dialogues")

# %% [markdown]
# [Dan writes this text cell: how the 60 dialogues are drawn, and why the list is fixed. Facts: notebook/notes/03_data.md, part 3]

# %%
N_DIALOGUES = 60    # our setting: the assignment asks for at least 50, and a few conversations may fail


def pick_dialogues(n, seed):
    """Draw n usable dialogues at random, half hotel and half restaurant."""
    rng = random.Random(seed)    # its own random generator, so other cells cannot change the draw
    n_restaurant = n // 2
    picked = rng.sample(usable["hotel"], n - n_restaurant) + rng.sample(usable["restaurant"], n_restaurant)
    return sorted(picked)


DIALOGUE_IDS = pick_dialogues(N_DIALOGUES, SEED)    # SEED comes from the setup section


def place_of(dialogue_id):
    """The domain, id and name of the hotel or restaurant a dialogue is about."""
    k = labels[dialogue_id]["knowledge"][0]
    return k["domain"], str(k["entity_id"]), knowledge_base[k["domain"]][str(k["entity_id"])]["name"]


# The 60 dialogues are fixed. The list is written out here, and we check that the draw gives the same
# dialogues. So a change in the data repository or in Python cannot change our sample unnoticed.
# The list stands in the notebook itself, so the check also runs on Kaggle, where our repository is not there.
FIXED_IDS = [
    65, 112, 202, 249, 508, 556, 862, 937, 957, 961,
    1012, 1046, 1143, 1405, 1504, 1547, 1553, 1639, 1790, 1823,
    1836, 1840, 2028, 2162, 2174, 2265, 2321, 2434, 2511, 2523,
    2623, 2725, 2758, 2965, 2966, 3003, 3077, 3127, 3325, 3385,
    3418, 3436, 3502, 3512, 3519, 3577, 3638, 3965, 3999, 4039,
    4401, 4425, 4523, 4798, 4910, 4986, 5052, 5109, 5187, 5345,
]
assert DIALOGUE_IDS == FIXED_IDS, "the draw differs from the fixed list of dialogues"
print("the draw gives the fixed list of", len(DIALOGUE_IDS), "dialogues")

# results/dialogue_ids.json holds the same list with the place of each dialogue, to read on GitHub.
# If the file is there, it must agree with the list above. If it is not there, we write it.
IDS_FILE = os.path.join("results", "dialogue_ids.json")
if os.path.exists(IDS_FILE):
    with open(IDS_FILE, encoding="utf-8") as f:
        saved_ids = json.load(f)["dialogue_ids"]
    assert saved_ids == FIXED_IDS, "the fixed list differs from the saved list in " + IDS_FILE
    print("same list as in", IDS_FILE)
else:
    os.makedirs("results", exist_ok=True)
    rows = []
    for i in DIALOGUE_IDS:
        domain, entity_id, name = place_of(i)
        rows.append({"dialogue_id": i, "domain": domain, "entity_id": entity_id, "entity_name": name})
    with open(IDS_FILE, "w", encoding="utf-8") as f:
        json.dump({"split": "test", "seed": SEED, "n": len(DIALOGUE_IDS),
                   "dialogue_ids": DIALOGUE_IDS, "dialogues": rows}, f, indent=1)
    print("wrote", IDS_FILE)

# %% [markdown]
# [Dan writes this text cell: what the agents get from the data and what only the evaluation gets. Facts: notebook/notes/03_data.md, part 4]

# %%
def format_history(history):
    """The dialogue with the user as text. The service's turns are called "Service", so that
    the Beginner does not mix them up with the Expert (it did in the first pilot, where they were "Assistant")."""
    return "\n".join(("User: " if turn["speaker"] == "U" else "Service: ") + turn["text"] for turn in history)


def review_sentences(domain, entity_id):
    """The name of the place and its reviews as a list of reviews, each a list of sentences."""
    place = knowledge_base[domain][str(entity_id)]
    return place["name"], [list(review["sentences"].values()) for review in place["reviews"].values()]


def gold_review_sentences(label):
    """The review sentences the dataset marks as relevant. The agents never see these."""
    return [knowledge_base[k["domain"]][str(k["entity_id"])]["reviews"][str(k["doc_id"])]["sentences"][str(k["sent_id"])]
            for k in label["knowledge"]]


# %%
# One example: the dialogue (what the Beginner gets), the size of the reviews (what the Expert gets),
# and the relevant review sentences and reference answer (what only the evaluation gets).
example_id = DIALOGUE_IDS[0]
example_domain, example_entity, _ = place_of(example_id)
example_name, example_reviews = review_sentences(example_domain, example_entity)

print("dialogue", example_id, "|", example_domain, "|", example_name)
print(format_history(logs[example_id]))
print()
print("reviews of this place:", len(example_reviews), "reviews,", sum(len(r) for r in example_reviews), "sentences")
print("relevant review sentences:")
for sentence in gold_review_sentences(labels[example_id]):
    print(" -", sentence)
print("reference answer:", labels[example_id]["response"])

# %%
# The chosen dialogues in numbers.
n_turns = [len(logs[i]) for i in DIALOGUE_IDS]
n_gold = [len(labels[i]["knowledge"]) for i in DIALOGUE_IDS]
places = {place_of(i)[:2] for i in DIALOGUE_IDS}

print(len(DIALOGUE_IDS), "dialogues:",
      sum(place_of(i)[0] == "hotel" for i in DIALOGUE_IDS), "hotel and",
      sum(place_of(i)[0] == "restaurant" for i in DIALOGUE_IDS), "restaurant, about", len(places), "different places")
print("turns in the dialogue with the user: median", statistics.median(n_turns), "| shortest", min(n_turns), "| longest", max(n_turns))
print("relevant review sentences per dialogue: median", statistics.median(n_gold), "| fewest", min(n_gold), "| most", max(n_gold))
