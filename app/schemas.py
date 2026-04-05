from pydantic import BaseModel

class PredictionRequest(BaseModel):
    product_id: int
    price: float
    promotion: int
    temperature: float
    rain: int
    month: int
    day_of_week: int

class PredictionResponse(BaseModel):
    predicted_units_sold: float