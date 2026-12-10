"""Train a scikit-learn pipeline and export it for the AI service.

Usage (from ml/):
    python src/train_sklearn.py --C 1.0
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import joblib
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score, roc_auc_score
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from data import load_split


def main() -> None:
    parser = argparse.ArgumentParser(description="Train sklearn model")
    parser.add_argument("--C", type=float, default=1.0, help="inverse regularization strength")
    parser.add_argument(
        "--out",
        type=Path,
        default=Path("../services/ai/models/sklearn_model.joblib"),
    )
    args = parser.parse_args()

    split = load_split()
    model = make_pipeline(StandardScaler(), LogisticRegression(C=args.C, max_iter=1000))

    cv_scores = cross_val_score(model, split.X_train, split.y_train, cv=5, scoring="roc_auc")
    model.fit(split.X_train, split.y_train)

    preds = model.predict(split.X_test)
    proba = model.predict_proba(split.X_test)[:, 1]
    metrics = {
        "cv_roc_auc_mean": round(float(cv_scores.mean()), 4),
        "test_accuracy": round(float(accuracy_score(split.y_test, preds)), 4),
        "test_f1": round(float(f1_score(split.y_test, preds)), 4),
        "test_roc_auc": round(float(roc_auc_score(split.y_test, proba)), 4),
        "params": {"C": args.C},
    }

    args.out.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, args.out)
    args.out.with_suffix(".metrics.json").write_text(json.dumps(metrics, indent=2))
    print(json.dumps(metrics, indent=2))
    print(f"saved model -> {args.out}")


if __name__ == "__main__":
    main()
