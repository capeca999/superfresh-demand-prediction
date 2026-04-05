from sqlalchemy.orm import Session
from app.models import SalesPrediction

def get_predictions(db: Session, product_id: int):
    return db.query(SalesPrediction).filter(SalesPrediction.product_id == product_id).all()

def create_prediction(db: Session, product_id: int, product_name: str, prediction_date, predicted_units: float, model_name: str):
    prediction = SalesPrediction(
        product_id=product_id,
        product_name=product_name,
        prediction_date=prediction_date,
        predicted_units=predicted_units,
        model_name=model_name
    )
    db.add(prediction)
    db.commit()
    db.refresh(prediction)
    return prediction