# Reproducibility notes

This deposit was prepared in December 2026 from the authors' original
Datathon working repositories (`flaredown_project`, private, and
`flaredown_project_public`). It reorganises those files (portable paths,
environment-variable API keys, `src/` layout) **without changing any
algorithm**, and records below exactly what survived, what did not, and what
can be regenerated.

## Pipeline (as run for the paper)

1. `notebooks/flaredown_cleaning_complete.ipynb` — `raw_data/export.csv`
   (Kaggle Flaredown, CC BY-NC-SA 4.0) → wide cleaned data (top-100 symptoms /
   top-100 conditions, LLM trackable-name deduplication via Gemini 2.5 Flash)
   → 20-day windows (10 input + 10 target) → user-level 80/20 split
   (seed 42). Final cohorts: **depression 489 users** (391 train / 98 test;
   21,034 train windows, 1,500 sampled test windows); **anxiety 581 users**
   (464 / 117; 25,945 train windows, 1,500 test windows).
2. `src/create_rf_datasets.py` — stratified (proportional, ≥1 per test user)
   sampling of exactly 1,500 test windows per condition.
3. `src/train_random_forest.py` — Random Forest (`MultiOutputRegressor`,
   100 trees, max depth 10, seed 42). **Regenerable** from step 2 outputs.
4. `src/prepare_rag_database.py` + `src/compute_embeddings.py` — RAG text /
   embedded databases from train windows. (Committed script is the
   depression version; the anxiety database was built by the analogous local
   variant — same construction, anxiety target — which was not retained
   separately. Embedding-RAG was disabled in the final runs.)
5. `src/train_llm_rag_with_dtw.py` — Euclidean prefilter (500) → DTW
   (radius 2) top-50 → prompt with top-3 cases + top-25 empirical distribution
   → LLM JSON forecast, 1,500 test windows, OpenRouter, ~temperature 0,
   retries. `src/train_dtw_only.py` is the same retrieval without the LLM.

## What is in this deposit

- ✅ All code above (path/key handling fixed; algorithms untouched).
- ✅ **Aggregate results for every run in the paper**: `evaluation_metrics.json`
  (overall + per-day MAE/RMSE/R², n_predictions), figures, and training
  summaries for Random Forest, DTW-only, and each LLM × condition — see
  `results/summary_metrics.csv` (regenerate: `python scripts/build_results_table.py`).
- ✅ Notebook **with its original cell outputs** (run logs/counts), pipeline
  and methodology flowcharts, `docs/METHODS.md` / `docs/RESULTS.md` as written
  for the manuscript.

## What was lost and is NOT in this deposit (honest inventory)

The original runs were executed on a laptop later reset; only files committed
to git survived. The following were git-ignored locally and are **not**
recovered here (they may still exist on the corresponding author's MacBook
Air — items marked † are worth retrieving before final deposit):

- † `raw_data/export.csv` — re-obtainable identically from Kaggle (above).
- † `cleaned_data/*` (cleaned/windowed CSVs) — regenerable from the notebook
  **if** seeds/config match; the notebook's stored outputs show the original
  run's counts for verification.
- † `llm_dataset/<condition>/llm_<condition>_test.csv` and
  `rag_<condition>_forecast_text_database.json` — regenerable via steps 2–4,
  subject to the anxiety-script caveat in step 4.
- † **`predictions.csv` per run (per-patient predictions + LLM reasoning)** —
  git-ignored (`*.csv`) and not committed. **Consequence:** the paper's paired
  statistical tests and Cohen's d values cannot be recomputed from this
  deposit alone; they were computed from these files at analysis time
  (script formerly in `publication_ready_tables_and_figures/`). Retrieving
  them from the MacBook Air would close this gap — they contain row-level
  patient data, so if recovered they should be deposited only under
  CC BY-NC-SA 4.0 / controlled access, never CC BY/CC0.
- Trained model pickles (`models/*.pkl`, `vector_db_depression.pkl`, ~200 MB)
  — excluded deliberately: pickle files are not portable/auditable, duplicate
  across folders, and one contains row-level derived features. Regenerate via
  steps 3–4 instead.
- Early/superseded analysis outputs (`archive-do-not-use/`,
  `publication_ready_tables_and_figures/` tables in the private repo's git
  history) — **excluded**: their numbers come from superseded runs (e.g. a
  pre-stratification test sample; GPT-OSS-120B depression MAE 0.57 there vs
  0.656 in the final committed metrics) and do not match the paper. They
  remain in the private repository history for audit.

## Known as-run inconsistencies (preserved, not silently harmonised)

- Qwen3 variant differs by condition: **Qwen3-32B (anxiety runs) vs
  Qwen3-235B-A22B-Thinking (depression runs)**.
- A depression **Gemini 2.5 Flash Lite** run is in `results/`; Gemini is
  proprietary and was excluded from the paper's ten *open-source* LLMs.
- DeepSeek run folders say `deepseek-v3.2` / `v3.2-exp`; the
  `evaluation_metrics.json` "model" fields are the authoritative identifiers.
- DTW-only metrics files carry a copy-pasted `"model": "openai/gpt-oss-20b"`
  field; the run folder names (`dtw-only`, `dtw-only-103025-0113`) are
  authoritative.
- A few runs have n_predictions 1,486–1,499 (patients failing all retries
  were excluded, per the training summaries).

## Verification performed for this deposit

- `scripts/build_results_table.py` regenerates the summary from committed
  JSON/CSVs and matches the manuscript's headline numbers (GPT-OSS-120B:
  anxiety MAE 0.649 / depression 0.656; RF: 0.660 / 0.698).
- `python -m py_compile src/*.py scripts/*.py` passes; no absolute
  `/Users/...` paths remain; the LLM script imports without a `config.py`
  (keys via environment).
- No API keys were found in the audited public-repository files or history
  filenames. (The corresponding author should still run a secret scan —
  e.g. `gitleaks` — over the full private-repo history before republishing.)

## Environment

Original environment was not pinned (loose `>=` requirements, macOS,
Python 3). `requirements.txt` preserves those ranges. Random Forest and
data-prep steps are seeded (42); LLM steps are temperature-controlled but
provider-side model revisions mean exact float-for-float reproduction of the
committed metrics should not be expected — the committed metrics are the
record of the as-run experiments.
