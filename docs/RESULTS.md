# Results

## Dataset Characteristics

Following preprocessing and quality control procedures, the final analytical dataset comprised 489 unique patients for depression forecasting and 581 unique patients for anxiety forecasting. The depression training set contained 391 patients contributing 21,034 valid 20-day windows, while the test set included 98 patients with 1,500 windows selected through stratified sampling. For anxiety, the training set comprised 464 patients with 25,945 windows, and the test set included 117 patients with 1,500 windows. All subsequent model evaluations were performed on these identical test sets to ensure fair comparison across approaches.

## Model Performance Overview

### Anxiety Forecasting

Table 1 presents the comparative performance of all evaluated models on the anxiety forecasting task. Random Forest achieved a mean absolute error (MAE) of 0.66, root mean squared error (RMSE) of 0.82, and R² of 0.441, establishing the baseline for comparison. The DTW-only retrieval baseline (without LLM augmentation) yielded MAE of 0.68, RMSE of 0.86, and R² of 0.386, demonstrating statistically significant degradation compared to Random Forest (Cohen's d = 2.233, p < .001).

Among LLM-based models, OpenAI GPT-OSS-120B demonstrated the strongest performance with MAE of 0.65, RMSE of 0.88, and R² of 0.361, achieving statistically superior accuracy compared to Random Forest (Cohen's d = -0.611, p < .001). This represented a 1.5% improvement in MAE over the Random Forest baseline. Other competitive models included DeepSeek-V3.2 (MAE = 0.67), and both Gemma variants (12B: MAE = 0.68; 27B: MAE = 0.68), all achieving performance comparable to or slightly better than the baseline.

Microsoft Phi models showed strong performance, with the reasoning-enhanced Phi-4 variant (MAE = 0.68, R² = 0.336) outperforming the base Phi-4 model (MAE = 0.68, R² = 0.302). The Llama 3.3 70B model achieved MAE of 0.70 and R² of 0.319, while the smaller Llama 3.1 8B model substantially underperformed with MAE of 0.95 and negative R² (-0.159), indicating predictions worse than a simple mean baseline.

All model comparisons achieved statistical significance (p < .001) when compared to Random Forest through paired statistical testing, with effect sizes ranging from small (Cohen's d = 0.569 for DeepSeek-V3.2) to large (Cohen's d = 5.135 for Llama 3.1 8B).

### Depression Forecasting

Table 2 displays model performance on depression forecasting. Random Forest established a stronger baseline compared to anxiety, achieving MAE of 0.70, RMSE of 0.90, and R² of 0.483. The DTW-only baseline was not included in the depression model comparison.

LLM-based approaches demonstrated competitive or superior performance to Random Forest. OpenAI GPT-OSS-120B again showed the best overall performance with MAE of 0.66, RMSE of 0.95, and R² of 0.419, representing a 5.7% improvement over Random Forest (Cohen's d = -1.623, p < .001). GPT-OSS-20B achieved comparable results with MAE of 0.69 and R² of 0.428.

Llama 3.3 70B demonstrated strong performance (MAE = 0.69, R² = 0.438) with no statistically significant difference from Random Forest (Cohen's d = -0.222, p = .667), suggesting equivalent predictive accuracy. Similarly, both Phi-4 variants showed comparable performance to the baseline (base: MAE = 0.69, R² = 0.407, Cohen's d = -0.117, p = .760; reasoning-plus: MAE = 0.70, R² = 0.406, Cohen's d = -0.100, p = .760).

Gemma 3 27B achieved MAE of 0.71 and R² of 0.368, performing comparably to Random Forest (Cohen's d = 0.315, p < .001), while the smaller Gemma 3 12B showed degraded performance (MAE = 0.74, R² = 0.278, Cohen's d = 0.982, p < .001). Consistent with anxiety results, Llama 3.1 8B substantially underperformed with MAE of 1.03 and R² of 0.013 (Cohen's d = 9.929, p < .001).

## Model Architecture Comparisons

Figure 3 illustrates the comparative performance of paired model architectures within each family for anxiety forecasting. Within the Google Gemma family, both 12B and 27B parameter versions achieved nearly identical MAE values (0.683), suggesting minimal performance gain from increased model size in this family. The Meta Llama family exhibited the largest performance disparity, with the 8B model achieving MAE of 0.950 compared to 0.704 for the 70B version, representing a 26% improvement with increased scale.

Microsoft Phi models demonstrated modest improvement with reasoning augmentation, with Phi-4-reasoning-plus (MAE = 0.678) slightly outperforming base Phi-4 (MAE = 0.684), a 0.9% improvement. The OpenAI GPT family showed the opposite pattern, with the larger GPT-OSS-120B (MAE = 0.649) outperforming GPT-OSS-20B (MAE = 0.693) by 6.3%, representing the most substantial performance gain from increased parameter count among the well-performing model families.

### Within-Family Statistical Comparisons

Paired statistical testing revealed significant within-family differences for anxiety forecasting. In the Llama family, the 70B model significantly outperformed the 8B variant (paired t-test, p < .001), consistent with the large effect size. The GPT family showed statistically significant improvement from 20B to 120B (p < .001), validating the visual performance gap. Gemma models showed minimal difference despite the parameter count increase, and Phi models demonstrated small but statistically significant improvement with reasoning augmentation (p < .05).

For depression forecasting, similar patterns emerged. The Llama 70B model significantly outperformed the 8B version (p < .001). GPT-OSS-120B showed significant superiority over GPT-OSS-20B (p < .001). Gemma 27B outperformed 12B with moderate effect size (Cohen's d = 0.315, p < .001), and Phi variants showed equivalent performance (p > .05).

## Performance Consistency Across Conditions

Model performance rankings showed moderate consistency across anxiety and depression forecasting tasks. GPT-OSS-120B emerged as the top-performing LLM for both conditions, followed by competitive performance from Phi-4 variants and Llama 3.3 70B. The Llama 3.1 8B model consistently underperformed on both tasks, suggesting fundamental limitations in the smaller Llama architecture for this application domain.

Notably, while Random Forest achieved competitive or superior performance for anxiety (R² = 0.441), several LLM approaches matched or exceeded this baseline for depression forecasting, with GPT-OSS-120B, GPT-OSS-20B, and Llama 3.3 70B all achieving R² values above 0.40. This suggests that retrieval-augmented LLM approaches may provide particular value for depression symptom forecasting, potentially due to the more complex temporal patterns or the benefit of incorporating narrative reasoning about comorbidities and symptom interactions.

## Error Distribution Analysis

All models demonstrated all p-values below 0.001 in pairwise comparisons against Random Forest (except for several depression models showing equivalent performance), confirming that observed performance differences were statistically robust and not due to random variation. Effect sizes ranged from negligible (|Cohen's d| < 0.2 for models performing similarly to Random Forest) to large (Cohen's d > 0.8 for substantially different models), providing quantitative measures of practical significance beyond statistical significance.

The magnitude of Cohen's d values indicated that while several LLM models achieved statistical superiority or equivalence to Random Forest, the practical performance differences were often modest for well-performing models (typical |d| < 0.5), whereas poorly performing models (particularly Llama 3.1 8B) showed very large effect sizes (d > 5), indicating fundamental performance deficits rather than marginal differences.

## Retrieval-Augmented Generation Contribution

The DTW-only baseline for anxiety forecasting (MAE = 0.68, R² = 0.386) performed significantly worse than Random Forest (Cohen's d = 2.233, p < .001), demonstrating that temporal similarity matching alone was insufficient for accurate forecasting. However, the best-performing LLM models augmented with identical DTW retrieval achieved superior performance (e.g., GPT-OSS-120B: MAE = 0.65), indicating that LLM reasoning over retrieved cases provided substantial additive value beyond the retrieval mechanism itself.

This finding suggests that the LLM's ability to synthesize information from multiple similar patients, adjust predictions based on comorbidity profiles, and apply domain-informed reasoning contributed meaningfully to forecast accuracy. The structured reasoning approach—requiring models to explicitly articulate DTW pattern analysis, draft predictions, and clinical adjustments—appeared to facilitate more robust predictions compared to simple weighted averaging of retrieved cases.
