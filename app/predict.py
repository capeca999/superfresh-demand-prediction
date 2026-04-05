import joblib
import pandas as pd
from app.config import MODEL_PATH

def predict_demand(data: dict):
    model = joblib.load(MODEL_PATH)

    df = pd.DataFrame([data])

    prediction = model.predict(df)[0]
    return float(prediction)