METHODS

Data Source and Study Population

This study utilized longitudinal health tracking data from the Flaredown platform, a patient-centered mobile application designed for individuals with chronic conditions to monitor symptoms, treatments, and contextual factors. The raw dataset contained self-reported daily check-ins from 42,283 users tracking multiple health metrics over time.

Data Preprocessing and Cleaning

Initial Data Standardization. Raw data underwent comprehensive preprocessing to ensure analytical consistency. Column names were standardized to lowercase with underscores, and data types were converted appropriately (datetime for temporal variables, numeric for severity scores, categorical for classification variables). Key structural columns were systematically identified, including user identifiers, check-in dates, trackable categories (symptoms versus conditions), trackable names, and severity values.

Data Quality Control. Missing value handling followed a multi-stage approach. Columns with greater than 70% missing data were excluded. For retained variables, forward-fill and backward-fill imputation was applied within each user-trackable combination to preserve temporal continuity in the longitudinal dataset. Records missing essential identifiers (user ID, date, or trackable name) were removed. Duplicate records—defined as identical user-date-trackable combinations—were eliminated, retaining the entry with the highest severity value.

Outlier management employed the interquartile range (IQR) method. Values exceeding the third quartile plus 1.5 times the IQR or falling below the first quartile minus 1.5 times the IQR were winsorized to these boundaries to preserve sample size while mitigating extreme value influence. Following quality control procedures, 2,221 users with sufficient high-quality data were retained for analysis.

Trackable Classification and Standardization. The dataset distinguished between symptoms (acute, observable experiences such as headache, nausea, fatigue) and conditions (chronic diagnoses such as fibromyalgia, inflammatory bowel disease, migraine). To address inconsistent naming conventions in user-reported data, we implemented a large language model (LLM)-based classification pipeline using Google Gemini 2.5 Flash via OpenRouter API to: (1) merge semantically equivalent trackables (e.g., "headache" and "headaches" consolidated to "headache"; "head hurts" and "headaches" both mapped to "headache"), (2) correct misclassified entries (e.g., reclassifying "sore throat" from condition to symptom), and (3) standardize clinical terminology. Anxiety and depression were explicitly classified as conditions given their chronic nature. The top 100 most frequently reported symptoms and top 100 conditions were retained for analysis.

Data Transformation to Wide Format. The longitudinal data structure was pivoted from long format (one row per user-date-trackable) to wide format (one row per user-date with trackables as columns). Separate column prefixes distinguished symptoms from conditions. For users tracking the same trackable multiple times on a given date, mean severity was computed. Demographic variables (age, sex, country) were preserved and merged into the final dataset.

Additional temporal features were engineered, including day of week, month, and weekend binary indicator. Anonymous sequential identifiers were assigned for privacy-preserving analysis. Users with fewer than 28 total observations were excluded to ensure sufficient data for time-series analysis, resulting in cleaned datasets with separate train/validation/test temporal splits.


Forecasting Dataset Construction

Window-Based Data Structure. To frame severity forecasting as a supervised learning task, we transformed the cleaned wide-format data into a windowed prediction structure: given 10 consecutive days of observations (days 1-10), predict the subsequent 10 days (days 11-20).

Windows were constructed using a sliding approach that generated multiple non-overlapping prediction instances per user when sufficient data existed. Each row in the forecasting dataset represented one 20-day window from a single user. Window validation criteria required: (1) 20 consecutive days of observations for the target condition (anxiety or depression), (2) maximum inter-day gap of 2 days or less to maintain temporal continuity, and (3) complete non-null target outcome data for all 10 forecast days.

Feature Construction. For each valid window, the following features were extracted from the input period (days 1-10). Target condition features for depression or anxiety included raw daily values for days 1 through 10 and aggregate statistics (mean, standard deviation, minimum, maximum, and median) over the 10-day input window. Comorbid mental health condition features consisted of mean and standard deviation of severity over days 1-10 for the alternate mental health condition (e.g., anxiety features for depression models, depression features for anxiety models). Symptom features included mean severity over days 1-10 for all tracked symptoms (fatigue, headache, nausea, pain, etc.). Chronic condition indicators were represented as binary presence indicators for all chronic conditions tracked during days 1-10. Demographics and temporal context features included patient age, sex, country, day of week for window start date, month of window start date, and weekend indicator (1 = weekend, 0 = weekday).

Target Variables. The forecast period (days 11-20) provided the prediction targets for depression models (target depression values for days 11 through 20) and anxiety models (target anxiety values for days 11 through 20).

Train-Test Split Strategy. To prevent data leakage and ensure robust model evaluation, train-test splits were performed at the user level. Users were randomly assigned to training (80%) or testing (20%) groups using a fixed random seed (42) for reproducibility.

Train-Test Split Strategy. To prevent data leakage and ensure robust model evaluation, train-test splits were performed at the user level. Users were randomly assigned to training (80%) or testing (20%) groups using a fixed random seed (42) for reproducibility.

Training sets contained all valid 20-day windows from users assigned to the training group. Test sets were constructed by stratified sampling to achieve exactly 1,500 windows from users in the testing group, with sampling performed proportionally across users to maintain representation while guaranteeing at least one window per test user when possible. This approach ensured: (1) no patient appeared in both training and testing sets, (2) adequate test set size for reliable evaluation, and (3) preservation of patient diversity in the test set through stratified sampling.

Final dataset composition for depression forecasting included a training set of 391 unique patients (21,034 total windows) and test set of 98 unique patients (1,500 windows), for a total of 489 unique patients post-filtering. For anxiety forecasting, the training set included 464 unique patients (25,945 total windows) and test set of 117 unique patients (1,500 windows), for a total of 581 unique patients post-filtering.

Forecasting Models

We evaluated three distinct forecasting approaches: Random Forest baseline, DTW-only retrieval baseline, and LLM-based DTW-augmented forecasting with multiple model architectures.


Random Forest Baseline

Preprocessing Pipeline. Prior to model training, the following preprocessing steps were applied to the random forest datasets. Categorical encoding used one-hot encoding for sex and country variables. Missing value imputation applied SimpleImputer with mean strategy to any remaining missing values in feature columns. Features entirely missing in the training set (all-NaN columns) were filled with zeros to maintain feature dimensionality consistency. Feature standardization applied StandardScaler to normalize all numeric features to zero mean and unit variance.

Model Architecture and Hyperparameters. A Random Forest regression model was implemented using scikit-learn's RandomForestRegressor wrapped in a MultiOutputRegressor to handle the 10 simultaneous target predictions (days 11-20). Hyperparameters were configured as follows: 100 trees (n_estimators), maximum depth of 10 levels, minimum samples to split a node of 5, minimum samples per leaf node of 2, square root of total features for maximum features considered at each split, random state of 42 for reproducibility, and parallel processing across all CPU cores (n_jobs = -1). Models were trained separately for depression and anxiety forecasting using condition-specific training sets.

Dynamic Time Warping (DTW) Retrieval Baseline

To isolate the contribution of temporal similarity matching from LLM inference, we implemented a DTW-only forecasting baseline that used retrieved similar patients' outcomes directly for prediction without language model augmentation.


Similarity Matching Algorithm. For each test patient, we applied a two-stage retrieval process. First, fast pre-filtering computed Euclidean distance between the test patient's 10-day primary condition trajectory and all training patients' trajectories, with the top 500 candidates selected based on lowest Euclidean distance. Second, precise DTW matching applied the FastDTW algorithm with radius constraint (radius=2) to the 500 candidates. DTW distances were computed using the primary condition trajectory (anxiety or depression days 1-10). The top-k most similar patients (k=25) were selected based on lowest DTW distance.

Forecast Generation. Predictions for days 11-20 were generated using inverse-distance weighted averaging of the retrieved patients' known outcomes according to the formula: ŷ_d = (Σ w_i · y_i,d) / (Σ w_i), where w_i = 1/(DTW_i + ε) are inverse-distance weights (with small constant ε = 10^-6 to avoid division by zero), and y_i,d is the actual severity on day d for retrieved patient i.

LLM-Based DTW-Augmented Forecasting

We developed a retrieval-augmented generation (RAG) system combining DTW-based temporal similarity retrieval with large language model reasoning to generate clinically-informed severity forecasts.

Training Data Transformation. Random Forest training datasets were transformed into structured text records for LLM processing. Each training window was converted to a natural language description including patient demographics (age, sex, country), primary condition trajectory (days 1-10 with daily values), comorbid symptom averages (fatigue, pain, headache, etc.), and known outcomes (days 11-20 for reference after retrieval). Text records were stored in JSON format containing 21,034 depression training windows and 25,945 anxiety training windows.


Retrieval Phase: DTW-Based Similar Patient Matching. For each test patient, the system retrieved similar historical cases using univariate DTW matching on the primary condition trajectory. A two-stage retrieval process was employed. First, Euclidean pre-filtering computed Euclidean distance on primary condition trajectory (anxiety or depression days 1-10) to all training patients and retained the top 500 candidates for computational efficiency. Second, univariate DTW matching applied FastDTW (radius=2) to the 500 candidates using only the primary condition time series. The system retrieved the top-k=50 most similar patients per test case based on lowest DTW distance.

Augmentation Phase: Prompt Construction. Retrieved cases were structured into prompts containing four key elements. First, a test patient summary included demographics, 10-day trajectory statistics (mean, trend, volatility), and comorbid symptom severities. Second, the top-3 most similar cases were presented; for each similar patient, the prompt included input trajectory (days 1-10) with trend description, actual outcomes (days 11-20) with outcome pattern, and demographics and comorbidities. Third, empirical distribution statistics computed from the top-25 retrieved cases included per-day statistics (mean, median, IQR, percentiles 10/25/75/90), distribution shape (skewness, modality), and histogram binning (0-4 severity scale). Fourth, structured reasoning instructions required LLM responses to include explicit reasoning tags: dtw_reasoning for analysis of retrieved cases and trajectory patterns, draft for initial prediction based on similar cases, clinical_adjustment for refinements using domain knowledge, and final JSON output with predicted values for days 11-20.

Generation Phase: LLM Inference. Multiple model architectures were evaluated via OpenRouter API. Parameter-varied models within families included Gemma (12B versus 27B parameters from Google), Llama (8B version 3.1 versus 70B version 3.3 parameters from Meta), GPT-OSS (20B versus 120B parameters from OpenAI), Phi (Base 4B versus Reasoning-Enhanced 4B from Microsoft), Qwen (32B versus 235B parameters), and DeepSeek V3.2 variants. Single architecture models included Gemini 2.5 Flash Lite from Google. Generation parameters were set to temperature of 0.2 (low randomness for consistency), maximum tokens of 10,000, and reasoning mode enabled for explicit chain-of-thought processing. Parallel processing used 16 concurrent workers processing test patients simultaneously.

Rate limiting and retry logic implemented a minimum of 0.5 seconds between API calls for rate limiting, up to 3 retry attempts per API call with exponential backoff, and up to 3 full pipeline retries per patient if parsing failed.


Response Parsing and Validation. LLM responses were parsed using marker-based extraction. Thinking extraction captured content between designated thinking markers, validating presence of required XML tags (dtw_reasoning, draft, clinical_adjustment). JSON extraction captured content between designated JSON markers, parsed and validated for all 10 required day keys (day_11 through day_20). Value validation converted all predictions to float and clipped to valid severity range [0, 4]. Invalid responses triggered retry with detailed error logging.

Model Evaluation Metrics

All models were assessed on identical held-out test sets (1,500 windows per condition) using consistent metrics. Per-day metrics were computed for each forecast day 11-20 and included Mean Absolute Error (MAE = mean of |y_i - ŷ_i|) and Root Mean Squared Error (RMSE = square root of mean squared errors). Overall metrics aggregated across all 10 forecast days included Mean Squared Error (MSE), Root Mean Squared Error (RMSE), Mean Absolute Error (MAE), and R² Score representing the proportion of variance explained (R² = 1 - SS_residual/SS_total). Per-patient metrics computed MAE, MSE, and RMSE per patient (averaged across their 10 forecast days) to enable paired comparisons for statistical testing.

Statistical Analysis

Model Comparison Framework. Models were compared using paired statistical tests at the patient level. For each test patient, we computed mean prediction error (MAE) across the 10-day forecast period. This produced paired samples suitable for within-subject comparison.


Normality assessment applied the Shapiro-Wilk test to error distributions (for samples with 5000 or fewer observations). If p > 0.05 (indicating normal distribution), parametric tests were used; otherwise, non-parametric alternatives were employed. Primary statistical tests included paired t-test for normally distributed paired differences and Wilcoxon signed-rank test for non-normally distributed pairs (non-parametric alternative).

Effect size quantification used Cohen's d, calculated as the standardized mean difference: d = (mean_1 - mean_2) / s_pooled. Interpretation thresholds were: |d| < 0.2 (negligible), 0.2-0.5 (small), 0.5-0.8 (medium), and >0.8 (large). Multiple comparison correction applied Bonferroni correction when comparing multiple models simultaneously (adjusted α = 0.05 / number of comparisons).

Cross-Model Architecture Analysis. Within each LLM family (Gemma, Llama, GPT-OSS, Phi), we conducted parameter-size comparisons to assess whether larger models yielded significantly improved forecasting accuracy. Performance metrics were visualized using grouped bar charts with family-specific color coding to facilitate visual inspection of size-related performance trends. Statistical comparisons between models employed paired t-tests or Wilcoxon signed-rank tests (for non-normal distributions) with Benjamini-Hochberg correction for multiple comparisons.
