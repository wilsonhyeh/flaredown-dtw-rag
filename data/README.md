# Source data — how to obtain it (not in this repo)

Patient-level data are **not** committed to this repository, for licence and
privacy reasons. Obtain them from the rights holder's public release:

- **Dataset:** Flaredown, "Chronic illness: symptoms, treatments and triggers"
  (dataset through the end of 2019)
- **Where:** https://www.kaggle.com/datasets/flaredown/flaredown-autoimmune-symptom-tracker
- **Licence:** CC BY-NC-SA 4.0 (attribution, non-commercial, ShareAlike)
- **File:** `export.csv` (≈686 MB uncompressed, 9 columns: `user_id, age, sex,
  country, checkin_date, trackable_id, trackable_type, trackable_name,
  trackable_value`). This is the file the MD+ Datathon 2025 "Chronic Illness
  Dataset" linked to.
- **Also linked from:** https://www.mdplus.community/programs/datathon/2025

Note there is no DOI for this dataset; cite the Kaggle URL + access date +
"dataset through end of 2019" snapshot description.

## Expected local layout (all git-ignored)

Place the download where the notebook expects it, then run the pipeline in
the order in `../README.md`:

```
raw_data/export.csv                                  <- Kaggle download goes here
cleaned_data/flaredown_cleaned.csv                   <- notebook output
cleaned_data/rf_depression_forecast{,_train,_test}.csv
cleaned_data/rf_anxiety_forecast{,_train,_test}.csv
random_forest_dataset/<condition>/random_forest_<condition>_{train,test}.csv
llm_dataset/<condition>/llm_<condition>_test.csv
llm_dataset/<condition>/rag_<condition>_forecast_text_database.json
llm_dataset/<condition>/rag_<condition>_forecast_embedded.json   (optional, embedding-RAG only)
```

If you redistribute any row-level file derived from `export.csv`, it remains
CC BY-NC-SA 4.0 with attribution to Flaredown and a note of changes (see
`../NOTICE`). Do not commit these files to a public git repository under a
different licence.
