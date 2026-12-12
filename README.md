# Does Agentic Self-Verification Reduce Hallucination in Financial RAG?


This project tests whether an agent that verifies its own answers and retries reduces hallucination when answering numeric questions from SEC 10-K and 10-Q filings. It also tests whether verification still works when the filing contradicts what the model would have guessed without evidence.

Four language models (Qwen3-32B, DeepSeek V4 Flash, GPT-4o-mini and Claude Haiku 5.5) answer 101 test questions about eight companies. Gold answers come from the filings' XBRL data. Each model is compared under static RAG and under a LangGraph agent loop with three verifiers, plus a retry-only variant that has no verifier.

## Main results

Test set, pooled over four models (404 answers per condition).

| Condition | Correct | Hallucinated | Abstained | Tokens per question |
|---|---|---|---|---|
| Static RAG | 91.6% | 10 | 24 | 1,840 |
| Agent, retry only (no verifier) | 97.5% | 10 | 0 | 1,970 |
| Agent, decomposed NLI | 97.0% | 5 | 7 | 3,340 |
| Agent, self-consistency | 97.8% | 9 | 0 | 11,300 |
| Agent, naive NLI | 73.3% | 10 | 98 | 2,900 |

- The agent loop improves accuracy, but the gain comes from retrying retrieval, not from verification. The retry-only variant matches every verifier at a fraction of the cost.
- Naive sentence-level NLI is harmful. It broke 88 correct answers, all of them direction questions, because NLI models cannot compare numbers.
- Decomposed NLI checks extracted values separately and computes the direction in code. It halves confident hallucinations (10 to 5) at the cost of 6 false rejections.
- Verification did not fail more often when the evidence contradicted the model's closed-book forecast.

The full write-up is in the report (NeurIPS format).

## Repository structure

```
src/
  llm.py                   OpenRouter client (temperature 0, thinking off, calls cached locally)
  prompts.py               answer prompt and closed-book forecast prompt
  prompts_agent.py         query rewrite, revise and value extraction prompts
  agent/graph.py           LangGraph agent loop (retrieve, draft, verify, accept, retry, abstain)
  verifiers/nli.py         DeBERTa-v3 NLI verifier (CPU, cached)
  verifiers/self_consistency.py
  retrieval/retriever.py   filing-scoped dense retrieval (nomic-embed-text + ChromaDB)
  evaluation/scoring.py    deterministic answer parsing and scoring
  ingest/parse_filing.py   HTML filing parser (table rows and text blocks)
scripts/                   one script per pipeline step (listed below)
notebooks/                 01 to 06, data overview through final results
data/
  raw/filings/             88 downloaded filings and manifest.csv
  raw/xbrl/                XBRL company facts (answer key)
  processed/               parsed blocks and chunks.jsonl (51,607 chunks)
  gold/                    dev.jsonl (20), test.jsonl (101), candidates.jsonl
results/
  runs/                    every model answer, per split, model and condition (JSONL)
  analysis/                summary tables, statistical tests, error cases
  figures/                 all figures used in the report and poster
  exploration/             trend scan, chunk statistics, retrieval evaluation
```

## Setup

Tested on Windows with Python 3.11 in a conda environment.

**1. Create the environment and install packages**

```powershell
conda create -n finrag python=3.11 -y
conda activate finrag
pip install -r requirements.txt
```

**2. Install Ollama and the embedding model**

Install Ollama from https://ollama.com, then run:

```powershell
ollama pull nomic-embed-text
```

Ollama must be running (`ollama serve`) whenever retrieval is used.

**3. Create a `.env` file in the repo root**

```
OPENROUTER_API_KEY=your_openrouter_key
SEC_USER_AGENT=Your Name your.email@example.com
```

`OPENROUTER_API_KEY` is needed to call the language models. `SEC_USER_AGENT` is needed only to download filings, because SEC EDGAR requires a contact in the user agent. The `.env` file is git-ignored and must never be committed.

**4. Check the installation**

```powershell
python scripts/verify_local.py
```

This checks files, imports, data and run files, and re-runs the analysis to confirm it reproduces the saved results. Add `--live` to also test Ollama retrieval, the NLI model and one cached model call.

## Reproducing the results

### Quick path: re-run the analysis from the saved answers (free, about a minute)

Every model answer is saved in `results/runs/`, so all tables, statistics and figures can be regenerated without calling any model.

```powershell
python scripts/analyze_results.py
python scripts/error_cases.py
```

Then open the notebooks to see the results. All of them are saved with their outputs, so they can be read on GitHub without running anything.

| Notebook | What it shows |
|---|---|
| `01_data_overview.ipynb` | Filings, XBRL series and trend breaks |
| `02_parsing_and_chunks.ipynb` | Parser check against XBRL and chunk statistics |
| `03_question_set.ipynb` | Dev and test questions, candidate labels |
| `04_retrieval_eval.ipynb` | Recall@k of the three retrieval setups |
| `05_dev_results.ipynb` | Closed-book probe and static RAG on dev, retrieval vs. model failures |
| `06_final_results.ipynb` | Final test results, McNemar tests, break analysis, entailment scores, cost and error cases |

### Full pipeline

Run the steps in order. Steps 1 to 4 build the data and index, and steps 5 to 9 run and analyze the experiments.

| Step | Command | What it does |
|---|---|---|
| 1 | `python scripts/download_filings.py` | Download 10-K and 10-Q filings from SEC EDGAR |
| 2 | `python scripts/scan_trend_breaks.py` | Build XBRL quarterly series and flag trend breaks |
| 3 | `python scripts/parse_all.py` then `python scripts/build_chunks.py` | Parse filings and build chunks |
| 4 | `python scripts/build_index.py` | Embed chunks with nomic-embed-text and store them in ChromaDB |
| 5 | `python scripts/build_questions.py` | Build the dev and test question sets |
| 6 | `python scripts/eval_retrieval.py` | Compare retrieval setups by Recall@k on tuning questions only |
| 7 | `python scripts/run_baselines.py --split test` | Closed-book probe and static RAG |
| 8 | `python scripts/run_agent.py --split test --verifier nli_decomp` | Agent loop (repeat with `nli`, `selfconsistency`, `retry_only`) |
| 9 | `python scripts/analyze_results.py` and `python scripts/error_cases.py` | Tables, McNemar tests, figures and error cases |

All design choices (NLI threshold, retry limit, verifier design) were fixed on the dev split before the test runs. Use `--split dev` for any tuning. Test-set summaries are hidden by default in `run_agent.py` and `run_baselines.py`.

Helper scripts:
- `preview_parse.py` shows one parsed filing for checking the parser by eye.
- `query_index.py` runs a quick retrieval check.
- `test_nli.py` sanity-checks the NLI verifier.
- `plot_trend_scan.py` and `plot_poster_trends.py` draw the trend figures.

## Notes

- Models are called through OpenRouter at temperature 0 with reasoning disabled. Self-consistency samples use temperature 0.7.
- Every LLM and NLI call is cached locally in `results/cache/`, so re-running a step on the same machine makes no new API calls. The cache is not included in the repository, so re-running the models elsewhere makes new (inexpensive) API calls. All saved answers in `results/runs/` are included, and they reproduce every reported number.
- The NLI verifier uses `MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli` from Hugging Face. It downloads on first use and runs on CPU.
- SEC filings are public U.S. government records.

## Acknowledgments

I express my gratitude towards Prof.Ryan Rad for his immense support,teachings throughout the course.I also want to thank the TAs and my peers for their inputs and help with this project. In line with the course policy, Claude was used for help with debugging and editing this readme.