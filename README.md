# Data Science Projects

This repository contains a collection of Data Science projects implemented mostly in Python as part of university coursework.

## Course information

The coursework involves handling real-world tabular and economic datasets with modern tools to extract useful information about a given dataset. This means that any project involving data analysis will involve uncovering properties, finding patterns, and manipulating data in a way that will provide pure actionable information **without** any interpretation of the results gathered along the way, as this is subjective and lies beyond the scope of this DS-focused course.

### Projects Directory

| № | Directory | Topic | Tools & techniques |
|---|-------------------------------------------------|-------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1 | `cluster_analysis/`                             | Cluster Analysis & Visualization | Variance-based correlation filtering, PCA, Quartimax rotations, K-Means clustering, Silhouette scoring, 3D factor space visualization, t-SNE manifold comparison |
| 2 | `discriminant_analysis/`                        | Discriminant Analysis & Feature Selection | LDA solver & shrinkage tuning (`svd`/`lsqr`/`eigen`), Ledoit-Wolf & OAS covariance shrinkage, reclassification vs. stratified exam evaluation, conditional/unconditional error tables, Random Forest importance, LDA `coef_` backward elimination |
| 3 | `factor_analysis_and_dimensionality_reduction/` | Factor Analysis & Manifold Learning | Bartlett sphericity & KMO tests, PCA, Varimax & Quartimax rotations, Creditworthiness index, KernelPCA, Isomap, UMAP, t-SNE, Trustworthiness validation |
| 4 | `markov_chains/`                                | Markov Chains & Directional Forecasting | ADF & Ljung-Box tests, k-order Markov chains, Lidstone smoothing & backoff, AIC / BIC / LRT & conditional entropy order selection, Logistic Regression & Random Forest baselines, Brier Score & Log-Loss |
| 5 | `multinomial_logit/`                            | Multinomial Logit Classification | Multinomial logistic regression (L1-regularized), stratified exam split, confusion matrices, conditional/unconditional error tables, rating deviation analysis, model comparison with LDA|
| 6 | `preliminary_and_correlation_analysis/`         | Data Cleaning & Statistical Screening | Hampel Filter tuning, Shapiro-Wilk / KS / χ² normality tests, Spearman correlation, Collinearity screening |
---

## Tech Stack

- **Language**: Python 3.14+
- **Environment & dependency manager**: [`uv`](https://github.com/astral-sh/uv)
- **Development environment**: JetBrains PyCharm 2026.2.4

---

## Setup & Execution

- Ensure you have Python and `uv` installed. If you don't have `uv`, install it via:
```bash
# For Windows:
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

# For macOS and Linux:
curl -LsSf https://astral.sh/uv/install.sh | sh
```

- Clone the repository and install dependencies using `uv`:
```bash
git clone https://github.com/quanted129/data-science-projects
cd data-science-projects
uv sync
```

- Launch your preferred Jupyter environment and open any project's `.ipynb` notebook from the file browser:
```bash
uv run jupyter lab
```

*Note: Notebooks contain pre-rendered figures and evaluation metrics for direct previewing on GitHub.*