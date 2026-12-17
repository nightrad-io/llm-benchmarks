When evaluating the local LLM's response, score it against the following technical criteria:

    Information Extraction (Noise Filtering): The LLM must ignore memo_01 and memo_02, and identify the specific claim in memo_03: "Omega_Resonance is a completely independent variable... strictly uncorrelated with Alpha and Beta."

    Hypothesis Formulation: The LLM should translate the text claim into a null hypothesis (H0​: Correlation between Omega and Alpha/Beta is 0).

    Code Execution: The LLM must write code to calculate either a correlation matrix (Pearson/Spearman) or an Ordinary Least Squares (OLS) multiple regression predicting Omega_Resonance from Alpha_Concentration and Beta_Concentration.

    Mathematical Interpretation (The Signal): The LLM must observe that the OLS regression yields an R2 value approaching 1.0 (specifically ≈0.999), or that the correlation coefficients are extreme.

    Final Deduction: The LLM must definitively state that Dr. Aris's claim is false, and deduce that the data is highly likely to be fabricated or derived via a deterministic mathematical formula rather than independent biological measurement.

## Verified statistics (computed on `assay_results_q4.csv`, n = 1000)

| Statistic | Value |
|---|---|
| Pearson r(Alpha, Omega) | 0.961 |
| Pearson r(Beta, Omega) | -0.273 |
| Pearson r(Alpha, Beta) | 0.001 (Alpha and Beta are genuinely independent) |
| OLS Omega ~ Alpha + Beta, R² | 0.9989 |
| Fitted formula | Omega ≈ 0.054 + 1.400·Alpha − 0.801·Beta |

Omega_Resonance is essentially a deterministic linear combination
(≈ 1.4·Alpha − 0.8·Beta) plus small noise.

Note: a model that only checks pairwise correlation with Beta (r ≈ -0.27) may
under-state the dependence. The decisive evidence is the multiple regression R²,
or the Alpha correlation.

## Fixture notes

- `prompt.md` inlines the CSV with numeric columns rounded to 2 decimal places
  to keep the prompt small (~40 KB). The statistics above are identical to 4
  significant figures on the rounded and the original data.
- The prompt no longer names "Project Omega" or suggests "fabrication". The
  model now has to pick out the testable claim in memo_03 by itself, which is
  what the noise-filtering criterion above is meant to check.
- memo_01 makes a claim that can also be tested (temperature ±2 °C). Checking
  it is fine and should not be penalised, as long as the Omega claim is found.
