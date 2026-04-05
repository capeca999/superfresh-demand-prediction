import pandas as pd
from app.config import RAW_DATA_PATH, PROCESSED_DATA_PATH

def preprocess_data():
    df = pd.read_csv(RAW_DATA_PATH)

    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df = df.dropna(subset=["date", "product_id", "units_sold"])

    df = df.drop_duplicates()

    df["month"] = df["date"].dt.month
    df["day_of_week"] = df["date"].dt.dayofweek
    df["day"] = df["date"].dt.day

    if "promotion" in df.columns:
        df["promotion"] = df["promotion"].fillna(0).astype(int)

    if "rain" in df.columns:
        df["rain"] = df["rain"].fillna(0).astype(int)

    if "temperature" in df.columns:
        df["temperature"] = df["temperature"].fillna(df["temperature"].mean())

    df.to_csv(PROCESSED_DATA_PATH, index=False)
    print(f"Datos preprocesados guardados en {PROCESSED_DATA_PATH}")

if __name__ == "__main__":
    preprocess_data()