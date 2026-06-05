from pathlib import Path
import logging

from pyspark.sql import SparkSession
from pyspark.sql.functions import current_timestamp

from config.settings import (
    RAW_PATH,
    BRONZE_PATH
)

# ---------------------------------------------------
# Logging
# ---------------------------------------------------

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


# ---------------------------------------------------
# Spark Session
# ---------------------------------------------------

def create_spark():

    spark = (
        SparkSession.builder
        .appName("AWSModernLakehouse-Bronze")
        .getOrCreate()
    )

    return spark


# ---------------------------------------------------
# Generic Loader
# ---------------------------------------------------

def ingest_dataset(
    spark,
    source_file,
    target_path
):

    logger.info(
        f"Reading {source_file}"
    )

    df = (
        spark.read
        .option("header", True)
        .option("inferSchema", True)
        .csv(str(source_file))
    )

    df = df.withColumn(
        "ingestion_timestamp",
        current_timestamp()
    )

    records = df.count()

    logger.info(
        f"Records loaded: {records}"
    )

    (
        df.write
        .mode("overwrite")
        .parquet(str(target_path))
    )

    logger.info(
        f"Written -> {target_path}"
    )


# ---------------------------------------------------
# Main
# ---------------------------------------------------

def main():

    spark = create_spark()

    datasets = [
        (
            RAW_PATH / "customers.csv",
            BRONZE_PATH / "customers"
        ),
        (
            RAW_PATH / "products.csv",
            BRONZE_PATH / "products"
        ),
        (
            RAW_PATH / "orders.csv",
            BRONZE_PATH / "orders"
        ),
    ]

    for source, target in datasets:

        ingest_dataset(
            spark,
            source,
            target
        )

    spark.stop()

    logger.info(
        "Bronze Layer Completed Successfully"
    )


if __name__ == "__main__":
    main()