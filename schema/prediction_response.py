# models/response.py
from typing import Dict, Optional
from datetime import datetime, timezone
from pydantic import BaseModel, Field

class PredictionResponse(BaseModel):
    predicted_category: str = Field(description="Top predicted class label.")
    confidence: float = Field(ge=0.0, le=1.0, description="Probability of the predicted class.")

    model_version: str = Field(description="Deployed model version.")

    timestamp_utc: datetime = Field(description="When the prediction was produced (UTC).")
    request_id: str = Field(description="Server-generated UUID for traceability.")

    model_config = {
        "json_schema_extra": {
            "examples": [{
                "predicted_category": "High",
                "confidence": 0.8732,
                "model_version": "1.0.0",
                "timestamp_utc": "2025-10-18T16:35:10.123456Z",
                "request_id": "4c1a5f5a-0b2e-4a5c-9a30-3e8d4b9b2c3e"
            }]
        }
    }

class ErrorResponse(BaseModel):
    detail: str
    request_id: str
