"""Dataset loading. Swap the body for your real data source (CSV, DB, S3, ...)."""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split


@dataclass(frozen=True)
class Split:
    X_train: np.ndarray
    X_test: np.ndarray
    y_train: np.ndarray
    y_test: np.ndarray


def load_split(test_size: float = 0.2, seed: int = 42) -> Split:
    data = load_breast_cancer()
    X_train, X_test, y_train, y_test = train_test_split(
        data.data,
        data.target,
        test_size=test_size,
        random_state=seed,
        stratify=data.target,
    )
    return Split(X_train, X_test, y_train, y_test)
