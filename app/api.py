from fastapi import FastAPI
from app.schemas import PredictionRequest, PredictionResponse
from app.predict import predict_demand

app = FastAPI(title="SuperFresh Demand Prediction API")

@app.get("/")
def root():
    return {"message": "API de predicción de demanda de SuperFresh"}

@app.post("/predict", response_model=PredictionResponse)
def predict(request: PredictionRequest):
    prediction = predict_demand(request.dict())
    return PredictionResponse(predicted_units_sold=prediction)