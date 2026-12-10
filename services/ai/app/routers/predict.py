from fastapi import APIRouter, HTTPException, status

from app.model_registry import registry
from app.schemas import PredictRequest, PredictResponse

router = APIRouter(tags=["predict"])


@router.post("/predict", response_model=PredictResponse)
def predict(body: PredictRequest) -> PredictResponse:
    if not registry.is_ready:
        raise HTTPException(
            status.HTTP_503_SERVICE_UNAVAILABLE,
            "model not loaded; run `make train-sklearn` first",
        )
    if len(body.features) != registry.n_features:
        raise HTTPException(
            status.HTTP_422_UNPROCESSABLE_ENTITY,
            f"expected {registry.n_features} features, got {len(body.features)}",
        )
    label, probability = registry.predict(body.features)
    return PredictResponse(label=label, probability=probability)
