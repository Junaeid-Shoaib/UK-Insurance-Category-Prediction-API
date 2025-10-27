# UK Insurance Category Prediction API

This project provides a machine-learning-powered REST API for predicting a customer’s insurance premium category (Low, Medium, or High) based on demographic and lifestyle information relevant to the UK market.

The model is trained on synthetic but realistic data that reflects UK-specific features such as income in GBP, occupation type, smoking habits, BMI, and deprivation indices derived from city-level IMD probabilities.

## Project Overview

- Goal: Predict the likely insurance premium category for a UK resident.
- Input features: Age, weight, height, income (GBP), smoker status, occupation, and city.
- Outputs: A classification label (Low, Medium, High) and confidence score.
- Tech stack: FastAPI, scikit-learn, pandas, numpy, Streamlit (frontend), Docker.

## Folder Structure

ML_PROJECT/
│
├── app.py # FastAPI application
├── model/
│ └── uk_insurance_model.pkl (excluded in GitHub)
├── dataset/
│ └── uk_life_insurance_100k_actuarial.csv
├── schema/ # Pydantic schemas
├── config/ # City IMD probability configuration
├── Dockerfile
└── requirements.txt


## Model File Notice

The trained model file `uk_insurance_model.pkl` is not included in this repository to keep the project lightweight.
To reproduce or test the API locally, you can retrain the model using the dataset provided or load the pre-built model included in the Docker image.

If you rebuild the model manually, save it inside the `model/` folder with the same filename.

## Running Locally

1. Create a virtual environment and install dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
2. Start the FastAPI server:
uvicorn app:app --reload

Docker Usage

To build and run the API in a container:

docker build -t uk-insurance-api .
docker run -p 8000:8000 uk-insurance-api

PI Example

POST /predict

Request body:
{
  "age": 45,
  "weight": 78.5,
  "height": 1.75,
  "income_gbp": 42000,
  "smoker": false,
  "city": "Manchester",
  "occupation": "office"
}
Response:
{
  "predicted_category": "Medium",
  "confidence": 0.81
}
Acknowledgements

Index of Multiple Deprivation (IMD) statistics – UK Government, Office for National Statistics.

Inspired by educational examples for FastAPI model deployment adapted for UK-specific data context.

