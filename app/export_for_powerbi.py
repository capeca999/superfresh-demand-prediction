import pandas as pd
import joblib
import os
from app.config import PROCESSED_DATA_PATH, MODEL_PATH

OUTPUT_PATH = "data/processed/powerbi_predictions.csv"

def export_powerbi_file():
    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError("Primero entrena el modelo con python -m app.train")

    df = pd.read_csv(PROCESSED_DATA_PATH)

    features = [
        "product_id",
        "price",
        "promotion",
        "temperature",
        "rain",
        "month",
        "day_of_week"
    ]

    model = joblib.load(MODEL_PATH)
    df["predicted_units_sold"] = model.predict(df[features])

    df.to_csv(OUTPUT_PATH, index=False)
    print(f"Fichero Power BI generado en {OUTPUT_PATH}")

if __name__ == "__main__":
    export_powerbi_file()