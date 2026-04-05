import pandas as pd
from sqlalchemy import create_engine, text
from app.config import DATABASE_URL, PROCESSED_DATA_PATH

engine = create_engine(DATABASE_URL)

def create_tables():
    with engine.begin() as conn:
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS sales (
                id SERIAL PRIMARY KEY,
                date DATE NOT NULL,
                product_id INT NOT NULL,
                product_name VARCHAR(255) NOT NULL,
                units_sold INT NOT NULL,
                price NUMERIC(10,2) NOT NULL,
                promotion INT NOT NULL,
                temperature NUMERIC(10,2),
                rain INT,
                month INT,
                day_of_week INT
            );
        """))

        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS predictions (
                id SERIAL PRIMARY KEY,
                prediction_date TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
                target_date DATE,
                product_id INT NOT NULL,
                product_name VARCHAR(255),
                predicted_units_sold NUMERIC(10,2) NOT NULL,
                model_name VARCHAR(100) NOT NULL
            );
        """))

        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS model_metrics (
                id SERIAL PRIMARY KEY,
                training_date TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
                model_name VARCHAR(100) NOT NULL,
                mae NUMERIC(10,4),
                rmse NUMERIC(10,4),
                r2 NUMERIC(10,4)
            );
        """))

def load_sales_to_postgres():
    df = pd.read_csv(PROCESSED_DATA_PATH)
    df["date"] = pd.to_datetime(df["date"]).dt.date
    df.to_sql("sales", engine, if_exists="append", index=False)
    print("Datos cargados en PostgreSQL correctamente")

if __name__ == "__main__":
    create_tables()
    load_sales_to_postgres()