"""Holds the loaded model in memory. Loaded once at startup."""
from __future__ import annotations

import logging
from pathlib import Path
from typing import Any

import joblib
import numpy as np

logger = logging.getLogger(__name__)


class ModelRegistry:
    def __init__(self) -> None:
        self._model: Any | None = None
        self._n_features: int | None = None

    def load(self, path: Path) -> None:
        if not path.exists():
            logger.warning("model not found at %s; predictions disabled until trained", path)
            return
        self._model = joblib.load(path)
        self._n_features = int(self._model.n_features_in_)
        logger.info("loaded model from %s (%d features)", path, self._n_features)

    @property
    def is_ready(self) -> bool:
        return self._model is not None

    @property
    def n_features(self) -> int | None:
        return self._n_features

    def predict(self, features: list[float]) -> tuple[int, float]:
        X = np.asarray([features], dtype=float)
        proba = float(self._model.predict_proba(X)[0, 1])
        return int(proba >= 0.5), proba


registry = ModelRegistry()
