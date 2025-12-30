from __future__ import annotations

from sklearn.linear_model import Ridge
from sklearn.pipeline import Pipeline

from data import build_preprocessor  # local module (same folder)


def build_model(X_sample):
    """
    Build a simple baseline model pipeline:
    - Preprocess: impute + scale numeric; impute + one-hot encode categorical
    - Regressor: Ridge (L2 regularized linear regression)
    """
    preprocessor = build_preprocessor(X_sample)
    model = Pipeline(
        steps=[
            ("preprocess", preprocessor),
            ("regressor", Ridge(alpha=1.0, random_state=None)),
        ]
    )
    return model
