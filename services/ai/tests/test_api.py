import numpy as np
import pytest
from fastapi.testclient import TestClient
from sklearn.linear_model import LogisticRegression

from app.main import app
from app.model_registry import registry

client = TestClient(app)


@pytest.fixture
def fitted_model():
    X = np.random.default_rng(0).normal(size=(60, 4))
    y = (X[:, 0] > 0).astype(int)
    registry._model = LogisticRegression().fit(X, y)
    registry._n_features = 4
    yield
    registry._model = None
    registry._n_features = None


def test_health_without_model():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_predict_returns_503_without_model():
    registry._model = None
    r = client.post("/v1/predict", json={"features": [1, 0, 0, 0]})
    assert r.status_code == 503


def test_predict_ok(fitted_model):
    r = client.post("/v1/predict", json={"features": [2.0, 0.0, 0.0, 0.0]})
    assert r.status_code == 200
    body = r.json()
    assert body["label"] == 1
    assert 0.0 <= body["probability"] <= 1.0


def test_predict_wrong_feature_count(fitted_model):
    r = client.post("/v1/predict", json={"features": [1.0, 2.0]})
    assert r.status_code == 422
