import pandas as pd
import joblib
from pathlib import Path

# ---------- Load model ----------
MODEL_PATH = Path(__file__).parent / "uk_insurance_model.pkl"
model = joblib.load(MODEL_PATH)
print("Model loaded from:", MODEL_PATH)

model_version = "1.0.0"

def predict_output(user_input: dict):
    input_df = pd.DataFrame([user_input])
    probs = model.predict_proba(input_df)[0]
    pred = model.classes_[probs.argmax()]
    confidence = round(probs.max(), 3)
    return pred, confidence
