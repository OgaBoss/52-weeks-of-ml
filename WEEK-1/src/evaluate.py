from __future__ import annotations

import argparse
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Evaluate a saved model on a CSV file")
    parser.add_argument("--model", type=str, required=True, help="Path to saved joblib model")
    parser.add_argument("--csv", type=str, required=True, help="Path to CSV with target column")
    parser.add_argument("--target", type=str, default="SalePrice", help="Target column name")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    model_path = Path(args.model)
    if not model_path.exists():
        raise FileNotFoundError(f"Model not found: {model_path}")

    model = joblib.load(model_path)

    df = pd.read_csv(args.csv)
    if args.target not in df.columns:
        raise ValueError(f"Target column '{args.target}' not found in provided CSV")

    X = df.drop(columns=[args.target])
    y = df[args.target]

    preds = model.predict(X)
    rmse = float(np.sqrt(mean_squared_error(y, preds)))
    mae = float(mean_absolute_error(y, preds))
    r2 = float(r2_score(y, preds))

    print({"rmse": rmse, "mae": mae, "r2": r2})


if __name__ == "__main__":
    main()
