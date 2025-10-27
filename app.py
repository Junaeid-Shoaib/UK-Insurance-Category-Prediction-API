from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from schema.user_input import Userinput
from datetime import datetime, timezone
from schema.prediction_response import PredictionResponse
from uuid import uuid4
from model.predict import model, model_version, MODEL_PATH, predict_output




app = FastAPI(title="UK Insurance Category API")



@app.get('/')
def home():
    return {'message': "Insurance prediction API"}
 
# ---------- Health ----------
@app.get("/health")
def health():
    import sys
    return {"status": "ok", 
            "version": model_version,
            "model_loaded": model is not None,
            "python": sys.executable, 
            "model_path": str(MODEL_PATH)}

@app.post("/predict", response_model=PredictionResponse)
def predict_premium(data: Userinput):
    user_input = {
        "bmi": data.bmi,
        "income_gbp": data.income_gbp,
        "age_group": data.age_group,
        "lifestyle_risk": data.lifestyle_risk,
        "deprivation_tier": data.deprivation_tier,
        "occupation": data.occupation,
    }

    try:
        pred, confidence = predict_output(user_input)
        request_id = str(uuid4())

        # You can return either a dict (FastAPI auto-validates) or explicitly call the model
        response = PredictionResponse(
            predicted_category=str(pred),
            confidence=float(confidence),
            probs=None,  # optional — only if you have full distribution
            model_version=model_version,
            timestamp_utc=datetime.now(timezone.utc),
            request_id=request_id,
        )

        return response  # Let FastAPI handle JSON + validation

    except Exception as e:
        # This is better practice than returning plain strings:
        raise HTTPException(status_code=500, detail=str(e))
        