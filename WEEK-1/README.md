# Week 1 — House Price Prediction (Tabular Regression)

This is the Week 1 project scaffold for the Kaggle "House Prices: Advanced Regression Techniques" dataset.

What you get here:
- A minimal yet complete script pipeline under `src/` to train and evaluate a baseline model.
- A starter notebook under `notebooks/` to follow the EDA → Baseline → Feature Engineering → Model → Evaluation flow.
- Folders for `data/`, `models/`, and `reports/`.

Dataset
- Kaggle: https://www.kaggle.com/c/house-prices-advanced-regression-techniques

Suggested steps
1. Download the dataset into `WEEK-1/data/` (see Data instructions below).
2. Do quick EDA with the notebook at `WEEK-1/notebooks/house-prices-starter.ipynb`.
3. Run a baseline model:
   - `just week1-train` to train a simple Ridge pipeline on one CSV.
   - `just week1-eval` to evaluate a saved model on a separate CSV.
4. Iterate with feature engineering and model tuning.
5. Record results in `WEEK-1/reports/week-01.md`.

Data
- Place files like `train.csv` and optionally `test.csv` into `WEEK-1/data/`.
- The provided scripts default to `SalePrice` as the target column.

Handy commands (in Dev Container)
- `just lab` — launch JupyterLab on port 8888.
- `just week1-train` — trains a baseline model and saves it to `WEEK-1/models/linreg.joblib`.
- `just week1-eval` — evaluates a trained model on a CSV.
- `just precommit-install` — install pre-commit git hooks.
- `just precommit-run` — run pre-commit hooks against all files.
