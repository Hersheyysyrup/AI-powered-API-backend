"""Creates a Predictive Maintenance Rest API
using Fast API that recieves readings predicts:
1. Failure : probablity that machine will fail
2. Anomaly detection """
import joblib
import pandas as pd
from fastapi import FastAPI

from app.features import COLUMNS, prepare
from app.schemas import Reading

app = FastAPI(title = "Predictive Maintenance API")
model = joblib.load("models/failure_model.joblib")
anomaly_model = joblib.load("models/anomaly_model,joblib")

@app.post("/predict")
def predict(reading: Reading):
    row = reading.model_dump()
    df = pd.DataFrame([{original: row[short] for original, short in COLUMNS.items()}])
    X = prepare(df)
    return{
        "failure_probablity": round(float(model.predict_proba(X)[0,1]), 3),
        "anomaly": bool(anomaly_model.predict(X)[0] == -1),
    }