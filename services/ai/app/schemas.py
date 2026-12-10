from pydantic import BaseModel, Field


class PredictRequest(BaseModel):
    features: list[float] = Field(..., min_length=1, max_length=512)


class PredictResponse(BaseModel):
    label: int
    probability: float
    model: str = "sklearn-logistic-regression"


class HealthResponse(BaseModel):
    status: str
    model_loaded: bool
