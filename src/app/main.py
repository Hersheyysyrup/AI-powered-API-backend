"""Creates a Predictive Maintenance Rest API
using Fast API that recieves readings predicts:
1. Failure : probablity that machine will fail
2. Anomaly detection """
import joblib
import pandas as pd
from fastapi import FastAPI

from app.features import COLUMNS, prepare
from app.schemas import Reading
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.database import Base, Record, engine

Base.metadata.create_all(engine)

app = FastAPI(title = "Predictive Maintenance API")
model = joblib.load("models/failure_model.joblib")
anomaly_model = joblib.load("models/anomaly_model.joblib")

@app.post("/predict")
def predict(reading: Reading):
    row = reading.model_dump()
    df = pd.DataFrame([{original: row[short] for original, short in COLUMNS.items()}])
    X = prepare(df)
    return{
        "failure_probablity": round(float(model.predict_proba(X)[0,1]), 3),
        "anomaly": bool(anomaly_model.predict(X)[0] == -1),
    }

@app.post("/ingest")
def ingest(reading: Reading):
    result = predict(reading)
    with Session(engine) as session:
        session.add(Record(reading.model_dump(), **result))
        session.commit()
    return result

@app.get("/history")
def history(limit: int = 20):
    with Session(engine) as session:
        query = select(Record).order_by(Record.id.desc()).limit(limit)
        return [
            {"id": r.id, "created_at": r.created_at, "reading": r.reading,
             "failure_probability": r.failure_probability, "anomaly": r.anomaly}
            for r in session.scalars(query)
        ]