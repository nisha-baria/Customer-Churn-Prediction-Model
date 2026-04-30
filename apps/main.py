import joblib
import os
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel
from serving.app_config import HOST, PORT, MODEL_NAME

print(f"Starting {MODEL_NAME}...")

app = FastAPI()

# Path setup
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "..", "models", "churn_calibrated.joblib")

model = None
try:
    # 101 KB vali file ne load karse
    model = joblib.load(MODEL_PATH)
    print("✅ Success: Model Loaded and Server is Ready!")
except Exception as e:
    print(f"❌ Error during loading: {e}")

class CustomerData(BaseModel):
    tenure: int
    monthly_charges: float
    total_charges: float
    support_tickets: int
    is_active: int

@app.get("/")
def home():
    return {"message": "API is Live", "model_loaded": model is not None}

@app.post("/predict")
def predict(data: CustomerData):
    if model is None: return {"error": "Model not loaded"}
    df = pd.DataFrame([data.dict()])
    prediction = model.predict(df)[0]
    return {"prediction": int(prediction)}