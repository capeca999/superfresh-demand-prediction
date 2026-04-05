from pyspark.sql import SparkSession
from pyspark.sql.functions import month, dayofweek, col

def run_spark_job():
    spark = SparkSession.builder \
        .appName("SuperFreshDemandProcessing") \
        .getOrCreate()

    df = spark.read.csv("data/raw/sales.csv", header=True, inferSchema=True)

    df = df.withColumn("month", month(col("date")))
    df = df.withColumn("day_of_week", dayofweek(col("date")))

    df.show(10)

    df.write.mode("overwrite").csv("data/processed/spark_sales_clean", header=True)

    spark.stop()

if __name__ == "__main__":
    run_spark_job()