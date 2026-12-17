# Forecasting Mental Health Symptom Trajectories — DTW-RAG code & results

**Article:** Yeh WHC, Reyes A, Wang G, Phan KH, Fulinara CP. *Forecasting Mental
Health Symptom Trajectories: A Retrieval-Augmented Generation Framework Using
Open-Source Language Models and Dynamic Time Warping.* ConductScience Journal
(open access, CC BY 4.0). This repository is the supporting code and aggregate
results deposit for that article.

## What this is

Given 10 days of daily self-tracked symptoms/conditions (days 1–10), forecast
depression or anxiety severity for days 11–20. Three approaches are compared
on identical held-out test windows (1,500 per condition, user-level split):

1. **Random Forest** baseline (`src/train_random_forest.py`)
2. **DTW-only** retrieval baseline — Dynamic Time Warping retrieves the most
   similar historical 10-day trajectories; the forecast is their empirical
   outcome distribution (`src/train_dtw_only.py`)
3. **DTW-RAG (LLM)** — the same DTW retrieval grounds an open-source LLM
   prompt (retrieved cases + per-day empirical distribution), and the LLM
   returns a structured reasoning block + JSON forecast
   (`src/train_llm_rag_with_dtw.py`)

Ten open-source LLMs were evaluated this way (GPT-OSS 20B/120B, Llama 3.1 8B /
3.3 70B, Gemma 3 12B/27B, Phi-4 / Phi-4-reasoning-plus, DeepSeek V3.2,
Qwen3), via OpenRouter at temperature ≈ 0 with retry/backoff. Best performer
for both conditions was GPT-OSS-120B (anxiety MAE 0.649; depression MAE 0.656,
a 5.7% MAE improvement over Random Forest). Full numbers:
[`results/summary_metrics.csv`](results/summary_metrics.csv) — regenerate with
`python scripts/build_results_table.py`. Narrative methods/results:
[`docs/METHODS.md`](docs/METHODS.md), [`docs/RESULTS.md`](docs/RESULTS.md).

## Repository map

```
notebooks/flaredown_cleaning_complete.ipynb   raw export.csv → cleaned + windowed datasets
src/train_random_forest.py                    RF baseline (per-horizon metrics)
src/create_rf_datasets.py                     user-level split + stratified 1,500-window test sample
src/validate_train_and_test.py                leakage / overlap checks
src/prepare_rag_database.py                   windowed CSV → RAG text database (depression; see docs)
src/compute_embeddings.py                     optional embedding-RAG precompute (off in final runs)
src/train_dtw_only.py                         DTW-only baseline
src/train_llm_rag_with_dtw.py                 DTW-RAG LLM pipeline (prompt, parsing, evaluation, figures)
src/generate_per_day_summaries.py             per-horizon RF summaries
src/compare_retrievals.py                     retrieval diagnostics
scripts/build_results_table.py                aggregate all run metrics → results/summary_metrics.csv
results/llm/<condition>/<run>/                evaluation_metrics.json + figures + training summary per run
results/random_forest/<condition>/            RF metrics CSVs + figures + training summaries
results/publication_figures/                  pipeline / methodology flowcharts (PDF + PNG)
data/README.md                                how to obtain the source data (not redistributed)
docs/                                         METHODS, RESULTS, DATA_AVAILABILITY, REPRODUCIBILITY, ETHICS
```

## Quick start

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # then set OPENROUTER_API_KEY (and OPENAI_API_KEY only for embedding-RAG)
```

1. Download the Flaredown export and place it at `raw_data/export.csv`
   (see [`data/README.md`](data/README.md) — Kaggle, CC BY-NC-SA 4.0).
2. Run `notebooks/flaredown_cleaning_complete.ipynb` → `cleaned_data/`
   (windowed `rf_<condition>_forecast.csv` + train/test files).
3. `python src/create_rf_datasets.py` → `random_forest_dataset/<condition>/*.csv`
4. `python src/train_random_forest.py --condition depression` (or `anxiety`)
5. Build the RAG database (depression: `python src/prepare_rag_database.py`;
   outputs land at repo root — move them under
   `llm_dataset/<condition>/` per `data/README.md`; the anxiety database was
   built by the analogous local variant, see `docs/REPRODUCIBILITY.md`).
6. `python src/train_llm_rag_with_dtw.py --condition depression --model openai/gpt-oss-120b`
   (run from the repo root; add `--max-patients` for a smoke run)
   or `python src/train_dtw_only.py --condition anxiety`
7. `python scripts/build_results_table.py`

> Full re-runs of step 6 cost real API spend (1,500 test windows × 10 models ×
> 2 conditions) and LLM outputs are not bit-reproducible across provider
> revisions. The committed `results/` are the as-run record; see
> `docs/REPRODUCIBILITY.md` for exactly what is and is not regenerable.

## Data & licences

- **Code:** MIT (`LICENSE`).
- **Source dataset:** Flaredown on Kaggle, **CC BY-NC-SA 4.0** — *not*
  redistributed in this repository (686 MB, exceeds GitHub limits and carries
  ShareAlike obligations). Attribution/licence details: `NOTICE`.
- **Aggregate results** in `results/`: authors' computed metrics/figures
  (no patient rows). Proposed Data Availability Statement:
  `docs/DATA_AVAILABILITY.md`.
- **Article:** CC BY 4.0 (ConductScience Journal).

## Citation

See `CITATION.cff`. If you use this code or the reported results, please cite
the article above.

## Authors

Wilson Hua Chen Yeh (UCLA David Geffen School of Medicine, corresponding
author) · Andrew Reyes (Northeast Ohio Medical University) · Geena Wang
(Western University of Health Sciences) · Katelyn Hoang Phan (UCLA School of
Dentistry) · Christian Paul Fulinara (Chicago College of Osteopathic
Medicine). Originally developed for the MD+ (MDplus) Datathon 2025.
