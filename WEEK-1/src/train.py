from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

# Ensure local imports from this folder work when executed as a script
THIS_DIR = Path(__file__).resolve().parent
if str(THIS_DIR) not in sys.path:
    sys.path.insert(0, str(THIS_DIR))

from data import split_features_target  # noqa: E402
from model import build_model  # noqa: E402


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Train baseline Ridge model for House Prices")
    parser.add_argument("--csv", type=str, required=True, help="Path to training CSV (with target)")
    parser.add_argument("--target", type=str, default="SalePrice", help="Target column name")
    parser.add_argument("--out", type=str, default="WEEK-1/models/linreg.joblib", help="Output model path")
    parser.add_argument("--test-size", type=float, default=0.2, help="Test split size for quick validation")
    parser.add_argument("--random-state", type=int, default=42, help="Random seed")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    df = pd.read_csv(args.csv)
    X, y = split_features_target(df, args.target)

    # Quick holdout split for immediate feedback
    X_train, X_val, y_train, y_val = train_test_split(
        X, y, test_size=args.test_size, random_state=args.random_state
    )

    model = build_model(X_train)
    model.fit(X_train, y_train)

    # Quick metrics on the holdout split
    preds = model.predict(X_val)
    rmse = float(np.sqrt(mean_squared_error(y_val, preds)))
    mae = float(mean_absolute_error(y_val, preds))
    r2 = float(r2_score(y_val, preds))

    print({"rmse": rmse, "mae": mae, "r2": r2})

    # Save model
    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, out_path)
    print(f"Saved model to {out_path}")


if __name__ == "__main__":
    main()
