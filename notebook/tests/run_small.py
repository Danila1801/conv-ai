"""Run a few dialogues through the real notebook sections, with the real model. For testing prompts.

    python notebook/tests/run_small.py <output folder> 508,1143,1406          (from the top folder of the repo)

It runs 02_setup, 03_data, 04_methodology and 05_run exactly as the notebook does,
only with a short list of dialogues. Without a GPU it takes about a minute per conversation.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ["CAI_WORK_DIR"] = sys.argv[1]
from load_sections import load  # noqa: E402

nb = load(["02_setup.py", "03_data.py", "04_methodology.py"])
nb["DIALOGUE_IDS"] = [int(x) for x in sys.argv[2].split(",")]
load(["05_run.py"], nb)
for record in nb["conversations"]:
    nb["print_conversation"](record)
