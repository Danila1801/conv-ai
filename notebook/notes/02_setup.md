# Notes for section 2, Setup (`02_setup.py`). Writer: Dan (decided by Goktug on 4 Dec). Code owner: Goktug

## What the code does

- Imports, and installs `sentence-transformers` if the machine does not have it (Expert B needs it).
- One cell with every setting. Nothing is set anywhere else.
- `get_model()` loads Qwen3-1.7B once. `generate(messages, max_new_tokens)` is the only place where the model is called. It returns the text, the number of new tokens and the number of prompt tokens.

## The settings and where each comes from

| Setting | Value | Where it comes from |
| --- | --- | --- |
| `MODEL_NAME` | `Qwen/Qwen3-1.7B` | The model of the course notebooks (Notebook 4, `query_qwen`) |
| `SEED` | 3407 | Notebook 2 (imports cell) and Notebook 4 (`run_pipeline_tot`) |
| `TEMPERATURE, TOP_P, TOP_K` | 0.7, 0.8, 20 | Qwen3-1.7B model card, values for the mode without thinking. Prompting lecture (18 Nov), PDF page 48: check the model card |
| thinking mode | off | Notebook 4, text above `query_qwen`: it is switched off because it makes the model much slower |
| `BEGINNER_MAX_NEW_TOKENS`, `EXPERT_MAX_NEW_TOKENS` | 300 | Our setting. Longest message in the pilots: see `results/pilot/pilot2-findings.md`. Prompting lecture PDF page 53: limit the output length |
| `MAX_MESSAGES` | 7 | Our setting. Odd number, so the Beginner writes the last message |
| `EMBEDDING_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Our setting. Model card opened 4 Dec: for information retrieval and sentence similarity, 384 numbers per sentence, cuts off after 256 word pieces (our longest review sentence has 62) |
| `TOP_K_SENTENCES` | 10 | Our setting. Measured on the 60 dialogues: see the notes for section 4 |
| `USE_SAVED_RESULTS` | False or True | Our switch: run everything again, or load the saved conversations |

## Things to say in the text

- One model plays both agents. They differ only in the system prompt and in what they see.
- Sampling is on (temperature 0.7). `set_seed` is called before every conversation with `SEED` plus the dialogue id, the same for both Experts. The seed is saved with the conversation (`config.conversation_seed`). The saved file is what our results are based on.
- On a machine without a GPU the model runs in full precision and takes about a minute per conversation (measured in this session, 4 CPUs). On a Kaggle T4 pilot 1 took about 24 seconds per conversation.

## Not checked

- That the seed gives the same conversation twice on Kaggle. It was tested on a CPU only (result in `results/pilot/pilot2-findings.md`). A GPU or another library version can give other text with the same seed.
- The Qwen3 context size and the sampling values were checked on the model card on 25 Nov (`docs/evidence.md`, row 16), not again today.

## A grader could ask

- Why temperature 0.7 and not 0? (Model card value for this mode. The course notebooks sample too.)
- Why is thinking mode off? (Speed, as in Notebook 4. Pilot 2 tried it for the Expert on three dialogues: 475 new tokens per conversation on average against 186 for Expert A.)
- What does `generate` return and why three things? (The token counts are our objective metric and the size of the Expert's prompt is the cost we compare.)
