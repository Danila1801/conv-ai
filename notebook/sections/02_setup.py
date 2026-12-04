# %% [markdown]
# ## 2. Setup
#
# _Text to write (Goktug): what this section prepares and in which order. Notes: `notebook/notes/02_setup.md`._

# %%
import json
import os
import re
import subprocess
import sys
import time

# The sentence encoder is used by Expert B. Kaggle has the package, a fresh machine may not.
try:
    import sentence_transformers  # noqa: F401
except ImportError:
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "sentence-transformers"], check=True)

# %% [markdown]
# ### 2.1 Settings
#
# _Text to write (Goktug): every number we chose ourselves is here, in one place. Say for each where it comes from._

# %%
# ---- the model, as in the course notebooks ----
MODEL_NAME = "Qwen/Qwen3-1.7B"
SEED = 3407                                   # the seed of the course notebooks. Conversation i is run with SEED + its dialogue id
# Sampling values of the Qwen3 model card for the mode without thinking.
TEMPERATURE, TOP_P, TOP_K = 0.7, 0.8, 20
BEGINNER_MAX_NEW_TOKENS = 300                 # our setting: the longest Beginner message in the first pilot had 112 tokens
EXPERT_MAX_NEW_TOKENS = 300                   # our setting: the longest Expert message in the third pilot had 153 tokens

# ---- the conversation ----
MAX_MESSAGES = 7                              # our setting: the cap. The Beginner writes the odd messages, so the last one is its

# ---- Expert B ----
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"   # a small sentence encoder
TOP_K_SENTENCES = 10                          # our setting: how many review sentences Expert B gets

# ---- running ----
# True: load the conversations we saved. False: run all conversations again (under one hour on a Kaggle T4).
USE_SAVED_RESULTS = False
ON_KAGGLE = os.path.exists("/kaggle/working")
WORK_DIR = "/kaggle/working" if ON_KAGGLE else os.environ.get("CAI_WORK_DIR", os.getcwd())
RESULTS_DIR = os.path.join(WORK_DIR, "results")
os.makedirs(RESULTS_DIR, exist_ok=True)

# %% [markdown]
# ### 2.2 The model
#
# _Text to write (Goktug): one model for both agents, thinking mode off, why. Notes: `notebook/notes/02_setup.md`._

# %%
_model, _tokenizer = None, None


def get_model():
    """Load the model once, the first time it is needed (same idea as get_qwen3_model in the course notebooks)."""
    global _model, _tokenizer
    if _model is None:
        import torch
        from transformers import AutoModelForCausalLM, AutoTokenizer

        _tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
        if torch.cuda.is_available():
            _model = AutoModelForCausalLM.from_pretrained(MODEL_NAME, torch_dtype="auto", device_map="auto")
        else:
            # no GPU: full precision on the CPU. Slow, only for small tests.
            _model = AutoModelForCausalLM.from_pretrained(MODEL_NAME, torch_dtype=torch.float32)
    return _model, _tokenizer


def set_seed(seed):
    """Start the random numbers of the sampling from a known point.
    We do this before every conversation, so one conversation can be made again without running the ones before it."""
    import torch
    torch.manual_seed(seed)


def generate(messages, max_new_tokens):
    """One call of the model. `messages` is a chat: a list of {"role": ..., "content": ...}.
    Returns the new text, the number of new tokens and the number of tokens in the prompt."""
    import torch

    model, tokenizer = get_model()
    text = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True,
                                         enable_thinking=False)       # thinking off, as in the course notebooks
    inputs = tokenizer([text], return_tensors="pt").to(model.device)
    with torch.no_grad():
        output = model.generate(**inputs, max_new_tokens=max_new_tokens, do_sample=True,
                                temperature=TEMPERATURE, top_p=TOP_P, top_k=TOP_K)
    new_ids = output[0][inputs.input_ids.shape[1]:]
    return tokenizer.decode(new_ids, skip_special_tokens=True).strip(), len(new_ids), inputs.input_ids.shape[1]
