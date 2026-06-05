import logging

from pyspark.sql import SparkSession
from pyspark.sql.functions import (
    lower,
    upper,
    trim,
    current_timestamp,
    lit
)

from config.settings import (
    BRONZE_PATH,
    SILVER_PATH
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


# ---------------------------------------------------
# Spark Session
# ---------------------------------------------------

def create_spark():

    return (
        SparkSession.builder
        .appName("AWSModernLakehouse-Silver")
        .getOrCreate()
    )


# ---------------------------------------------------
# Customers Transformation
# ---------------------------------------------------

def transform_customers(spark):

    df = spark.read.parquet(
        str(BRONZE_PATH / "customers")
    )

    df = df.dropDuplicates(
        ["customer_id"]
    )

    df = (
        df.withColumn(
            "email",
            lower(trim(df.email))
        )
        .withColumn(
            "first_name",
            trim(df.first_name)
        )
        .withColumn(
            "last_name",
            trim(df.last_name)
        )
    )

    df = (
        df.withColumn(
            "processing_timestamp",
            current_timestamp()
        )
        .withColumn(
            "record_source",
            lit("customers")
        )
        .withColumn(
            "pipeline_version",
            lit("1.0")
        )
    )

    (
        df.write
        .mode("overwrite")
        .parquet(
            str(
                SILVER_PATH / "customers"
            )
        )
    )

    logger.info(
        "Customers transformed"
    )


# ---------------------------------------------------
# Products Transformation
# ---------------------------------------------------

def transform_products(spark):

    df = spark.read.parquet(
        str(BRONZE_PATH / "products")
    )

    df = df.filter(
        df.price > 0
    )

    df = df.filter(
        df.stock >= 0
    )

    df = df.withColumn(
        "category",
        upper(trim(df.category))
    )

    df = (
        df.withColumn(
            "processing_timestamp",
            current_timestamp()
        )
        .withColumn(
            "record_source",
            lit("products")
        )
        .withColumn(
            "pipeline_version",
            lit("1.0")
        )
    )

    (
        df.write
        .mode("overwrite")
        .parquet(
            str(
                SILVER_PATH / "products"
            )
        )
    )

    logger.info(
        "Products transformed"
    )


# ---------------------------------------------------
# Orders Transformation
# ---------------------------------------------------

def transform_orders(spark):

    df = spark.read.parquet(
        str(BRONZE_PATH / "orders")
    )

    df = df.filter(
        df.total_amount > 0
    )

    df = df.filter(
        df.quantity > 0
    )

    df = df.withColumn(
        "order_status",
        upper(trim(df.order_status))
    )

    df = (
        df.withColumn(
            "processing_timestamp",
            current_timestamp()
        )
        .withColumn(
            "record_source",
            lit("orders")
        )
        .withColumn(
            "pipeline_version",
            lit("1.0")
        )
    )

    (
        df.write
        .mode("overwrite")
        .parquet(
            str(
                SILVER_PATH / "orders"
            )
        )
    )

    logger.info(
        "Orders transformed"
    )


# ---------------------------------------------------
# Main
# ---------------------------------------------------

def main():

    spark = create_spark()

    transform_customers(spark)
    transform_products(spark)
    transform_orders(spark)

    spark.stop()

    logger.info(
        "Silver Layer Completed Successfully"
    )


if __name__ == "__main__":
    main()