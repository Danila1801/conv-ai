# %% [markdown]
# # Run the judge on saved conversations
#
# Not part of the hand-in. This cell stands in for sections 5.1 and 5.2 when only the judge has to run on Kaggle:
# it loads the saved conversations and runs none of them again. `notebook/run_judge.ipynb` is built from
# `02_setup.py`, `03_data.py`, this file, `07_judge.py` and `judge_known_answers.py`.

# %%
import urllib.request

import pandas as pd

# The saved conversations. Change the address to judge another file, for example the one of a branch.
CONVERSATIONS_URL = "https://raw.githubusercontent.com/Danila1801/conv-ai/main/results/conversations.jsonl"
CONVERSATIONS_PATH = os.path.join(RESULTS_DIR, "conversations.jsonl")
if not os.path.exists(CONVERSATIONS_PATH):
    urllib.request.urlretrieve(CONVERSATIONS_URL, CONVERSATIONS_PATH)
with open(CONVERSATIONS_PATH, encoding="utf-8") as f:
    conversations = [json.loads(line) for line in f if line.strip()]
print(len(conversations), "conversations about", len({record["dialogue_id"] for record in conversations}), "dialogues")
