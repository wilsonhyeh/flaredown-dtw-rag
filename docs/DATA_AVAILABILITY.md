# Data Availability Statement — proposed text for the article / proof

**Status: DRAFT for corresponding-author confirmation at signing.**
Fill the bracketed repository DOI/accession once minted (ConductScience Data,
Zenodo, or Dryad) — shareable deposits need a DOI before publication.

## Proposed statement

> The Flaredown chronic-illness symptom-tracker dataset used in this study is
> publicly available from Kaggle (Flaredown, "Chronic illness: symptoms,
> treatments and triggers", dataset through the end of 2019 snapshot, accessed
> [date]) at https://www.kaggle.com/datasets/flaredown/flaredown-autoimmune-symptom-tracker.
> The dataset is licensed under the Creative Commons
> Attribution-NonCommercial-ShareAlike 4.0 licence (CC BY-NC-SA 4.0); it is not
> redistributed in the supporting deposit, and any row-level derived files
> remain under CC BY-NC-SA 4.0 with attribution to Flaredown.
>
> The analysis code, prompts, run configurations and aggregate evaluation
> results (per-model MAE/RMSE/R², per-horizon metrics, figures and training
> summaries; no patient-level rows) are deposited at [repository DOI/accession]
> and mirrored at https://github.com/wilsonhyeh/flaredown-dtw-rag
> under the MIT licence for code (aggregate results CC BY 4.0).
> Per-patient prediction files from the original runs were not retained in the
> deposit; paired statistical tests reported in the article were computed from
> those files (see docs/REPRODUCIBILITY.md).

## How to fill the ConductScience "Data and code" declaration

Article text (incl. tables/figures): **CC BY 4.0** (journal default).

Supporting data/code choose separately (§3 of the agreement) — recommend:

| Item | Where readers get it | Licence to record |
|---|---|---|
| Flaredown source dataset | "It is in a repository already" — Kaggle URL above | CC BY-NC-SA 4.0 (rights holder's terms; not ours to relicense) |
| Code + prompts + aggregate results | "Deposit it with ConductScience Data" **or** "in a repository already" — minted DOI + GitHub companion URL | MIT (code) / CC BY 4.0 (aggregate results & docs) — split licence, as in recent ConductScience Data bundles |
| Row-level derived datasets (`cleaned_data/`, `llm_dataset/*.csv/json`, `predictions.csv`) | Not deposited publicly (if recovered from the authors' machines, deposit only under CC BY-NC-SA 4.0 or controlled access — do **not** use CC BY/CC0) | CC BY-NC-SA 4.0 |

Copyright holder to record: **The authors** (confirm no employer claim and no
Crown/US-government status before signing).

> ⚠️ The recorded licence language in the signed agreement is what prints in
> the proof and published article. Do not record CC BY/CC0 for anything
> derived row-by-row from Flaredown, and do not name a DOI that has not yet
> been minted — obtain it first, or confirm in writing with
> research@conductscience.org that minting between signing and proof is
> acceptable.
