# %% [markdown]
# ### 5.3 The LLM judge
#
# [Dan writes this text cell: why an LLM judge, which model it is and why, and the four questions it answers. Facts: notebook/notes/07_judge.md, part 1]

# %%
import csv

JUDGE_MODEL_NAME = "Qwen/Qwen2.5-3B-Instruct"    # not the model of the agents, so the judge does not rate its own kind of text
JUDGE_MAX_NEW_TOKENS = 200                       # our setting: room for one small JSON object with one sentence

# The four questions about a final reply. The judge gets one question per call.
JUDGE_CRITERIA = {
    "appropriateness": "Is the reply fluent, and does it fit naturally after the user's last message, "
                       "as a turn of the service that speaks to the user?",
    "aspect_accuracy": "Does the reply give relevant and useful information about the thing the user asked about?",
    "sentiment_accuracy": "Does the share of positive and negative opinion in the reply match the review sentences?",
    "fulfilled": "Does the reply answer what the user asked, and does what it says agree with the review sentences?",
}
YES_NO_CRITERIA = ["fulfilled"]    # answered with yes or no. The other three get a score from 1 to 5
SCALE = "1 = not at all, 2 = mostly not, 3 = partly, 4 = mostly, 5 = fully"


def judge_prompt(criterion):
    """The system prompt for one question. It is built like the judge prompt of Notebook 3: role, task, output format."""
    if criterion in YES_NO_CRITERIA:
        how, score_line = 'Answer with "yes" or "no".', '"score": "yes" or "no"'
    else:
        how, score_line = f"Give a score from 1 to 5: {SCALE}.", '"score": a whole number from 1 to 5'
    return f"""### Role
You are a judge of replies that a booking service for hotels and restaurants wants to send to a user.

### What you get
- the dialogue between the user and the service,
- review sentences that customers wrote about the place, all about the thing the user asks about,
- the reply that the service wants to send next.

### Task
Judge the reply on this one question only:
{JUDGE_CRITERIA[criterion]}
{how}
Then explain your answer in one short sentence.

### Output format (strict)
Return only:

<JSON>
{{
  {score_line},
  "explanation": "one short sentence"
}}
</JSON>"""


def judge_input(record):
    """What the judge sees of one conversation: the dialogue with the user, the relevant review sentences
    and the final reply. It does not see which Expert was used, and not the messages between the agents."""
    reviews = "\n".join("- " + sentence for sentence in record["gold_reviews"])
    return (f"Dialogue:\n{format_history(record['history'])}\n\n"
            f"Review sentences:\n{reviews}\n\n"
            f"Reply to judge:\n{record['final_reply']}")


# %% [markdown]
# [Dan writes this text cell: how one call of the judge works (greedy decoding, the JSON answer, the second try), and what is saved. Facts: notebook/notes/07_judge.md, part 2]

# %%
_judge_model, _judge_tokenizer = None, None


def get_judge_model():
    """Load the judge model once, the first time it is needed (as get_qwen2_model in Notebook 3)."""
    global _judge_model, _judge_tokenizer
    if _judge_model is None:
        import torch
        from transformers import AutoModelForCausalLM, AutoTokenizer

        _judge_tokenizer = AutoTokenizer.from_pretrained(JUDGE_MODEL_NAME)
        if torch.cuda.is_available():
            _judge_model = AutoModelForCausalLM.from_pretrained(JUDGE_MODEL_NAME, torch_dtype="auto", device_map="auto")
        else:
            # no GPU: full precision on the CPU. Slow, only for small tests.
            _judge_model = AutoModelForCausalLM.from_pretrained(JUDGE_MODEL_NAME, torch_dtype=torch.float32)
    return _judge_model, _judge_tokenizer


def ask_judge(messages):
    """One call of the judge model. Greedy decoding: the same input always gives the same answer."""
    import torch

    model, tokenizer = get_judge_model()
    text = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
    inputs = tokenizer([text], return_tensors="pt").to(model.device)
    with torch.no_grad():
        # do_sample=False is greedy decoding. The sampling values of the model are switched off with None.
        output = model.generate(**inputs, max_new_tokens=JUDGE_MAX_NEW_TOKENS, do_sample=False,
                                temperature=None, top_p=None, top_k=None)
    return tokenizer.decode(output[0][inputs.input_ids.shape[1]:], skip_special_tokens=True).strip()


def parse_judge_answer(raw, criterion):
    """Cut the JSON object out of the judge's answer and check the score. Returns the score and the explanation.
    The score is None if the answer cannot be read, and then the whole answer is returned in place of the explanation.
    For a yes or no question, yes is 1 and no is 0."""
    # the object inside the tags, as in Notebook 3. If the tags are missing, any {...} in the answer.
    match = re.search(r"<JSON>(.*?)</JSON>", raw, re.DOTALL) or re.search(r"(\{.*\})", raw, re.DOTALL)
    if not match:
        return None, raw
    try:
        data = json.loads(match.group(1))
        answer = str(data["score"]).strip().lower()
    except (json.JSONDecodeError, KeyError, TypeError):
        return None, raw
    if criterion in YES_NO_CRITERIA:
        score = {"yes": 1, "no": 0}.get(answer)
    else:
        score = int(answer) if answer in ["1", "2", "3", "4", "5"] else None
    if score is None:
        return None, raw
    return score, str(data.get("explanation", ""))


def judge_reply(record, criterion):
    """Ask the judge one question about one conversation. Returns the score, the explanation and the number of tries.
    If the answer cannot be read we ask once more, then the score stays empty."""
    messages = [{"role": "system", "content": judge_prompt(criterion)},
                {"role": "user", "content": judge_input(record)}]
    raw = ask_judge(messages)
    score, explanation = parse_judge_answer(raw, criterion)
    if score is not None:
        return score, explanation, 1
    # Greedy decoding would give the same answer again. So the second try shows the judge its answer and says what was wrong.
    messages += [{"role": "assistant", "content": raw},
                 {"role": "user", "content": "I could not read this answer. Answer again in the output format, "
                                             "with nothing before <JSON> and nothing after </JSON>."}]
    raw = ask_judge(messages)
    score, explanation = parse_judge_answer(raw, criterion)
    return score, explanation, 2


# %%
JUDGE_SCORES_PATH = os.path.join(RESULTS_DIR, "judge_scores.csv")
# Where our saved judge scores can be downloaded from, if the file is not on this machine.
SAVED_JUDGE_SCORES_URL = "https://raw.githubusercontent.com/Danila1801/conv-ai/main/results/judge_scores.csv"


def run_judge(conversations, path):
    """Ask the judge every question about every conversation and add each answer to the file.
    An answer that is already in the file is not asked again, so a run that was stopped can go on."""
    if os.path.exists(path):
        saved = pd.read_csv(path)
        done = set(zip(saved["dialogue_id"], saved["expert"], saved["criterion"]))
    else:
        done = set()
        with open(path, "w", encoding="utf-8", newline="") as f:
            csv.writer(f).writerow(["dialogue_id", "expert", "criterion", "score", "explanation", "tries"])
    for record in conversations:
        for criterion in JUDGE_CRITERIA:
            if (record["dialogue_id"], record["expert_version"], criterion) in done:
                continue
            score, explanation, tries = judge_reply(record, criterion)
            with open(path, "a", encoding="utf-8", newline="") as f:
                csv.writer(f).writerow([record["dialogue_id"], record["expert_version"], criterion, score, explanation, tries])
        print(f"judged dialogue {record['dialogue_id']}, Expert {record['expert_version']}", flush=True)


if not USE_SAVED_RESULTS:
    run_judge(conversations, JUDGE_SCORES_PATH)
elif not os.path.exists(JUDGE_SCORES_PATH):
    import urllib.request
    urllib.request.urlretrieve(SAVED_JUDGE_SCORES_URL, JUDGE_SCORES_PATH)

judge_answers = pd.read_csv(JUDGE_SCORES_PATH)    # one row per conversation and question
print(len(judge_answers), "answers of the judge,", judge_answers["score"].isna().sum(), "could not be read,",
      (judge_answers["tries"] == 2).sum(), "needed a second try")

# One row per conversation, one column per question. For "fulfilled", 1 is yes and 0 is no.
judge_scores = judge_answers.pivot(index=["dialogue_id", "expert"], columns="criterion", values="score").reset_index()
judge_scores = judge_scores[["dialogue_id", "expert"] + list(JUDGE_CRITERIA)]
judge_scores.head(4)
