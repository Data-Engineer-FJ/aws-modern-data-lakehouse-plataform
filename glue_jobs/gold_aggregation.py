import logging

from pyspark.sql import SparkSession
from pyspark.sql.functions import (
    count,
    sum,
    avg,
    round,
    current_timestamp,
    lit
)

from config.settings import (
    SILVER_PATH,
    GOLD_PATH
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
        .appName("AWSModernLakehouse-Gold")
        .getOrCreate()
    )


# ---------------------------------------------------
# Customer Metrics
# ---------------------------------------------------

def build_customer_metrics(spark):

    customers = spark.read.parquet(
        str(SILVER_PATH / "customers")
    )

    result = (
        customers
        .groupBy("customer_segment")
        .agg(
            count("*").alias(
                "total_customers"
            )
        )
        .withColumn(
            "processing_timestamp",
            current_timestamp()
        )
        .withColumn(
            "dataset_name",
            lit("gold_customer_metrics")
        )
    )

    (
        result.write
        .mode("overwrite")
        .parquet(
            str(
                GOLD_PATH /
                "gold_customer_metrics"
            )
        )
    )

    logger.info(
        "gold_customer_metrics created"
    )


# ---------------------------------------------------
# Product Metrics
# ---------------------------------------------------

def build_product_metrics(spark):

    products = spark.read.parquet(
        str(SILVER_PATH / "products")
    )

    result = (
        products
        .groupBy("category")
        .agg(
            count("*").alias(
                "total_products"
            ),
            round(
                avg("price"),
                2
            ).alias(
                "avg_price"
            ),
            sum("stock").alias(
                "total_stock"
            )
        )
        .withColumn(
            "processing_timestamp",
            current_timestamp()
        )
        .withColumn(
            "dataset_name",
            lit("gold_product_metrics")
        )
    )

    (
        result.write
        .mode("overwrite")
        .parquet(
            str(
                GOLD_PATH /
                "gold_product_metrics"
            )
        )
    )

    logger.info(
        "gold_product_metrics created"
    )


# ---------------------------------------------------
# Sales Metrics
# ---------------------------------------------------

def build_sales_metrics(spark):

    customers = spark.read.parquet(
        str(SILVER_PATH / "customers")
    )

    orders = spark.read.parquet(
        str(SILVER_PATH / "orders")
    )

    joined = (
        orders.join(
            customers,
            "customer_id",
            "left"
        )
    )

    result = (
        joined
        .groupBy("city")
        .agg(
            count("*").alias(
                "total_orders"
            ),
            round(
                sum("total_amount"),
                2
            ).alias(
                "total_revenue"
            ),
            round(
                avg("total_amount"),
                2
            ).alias(
                "avg_ticket"
            )
        )
        .withColumn(
            "processing_timestamp",
            current_timestamp()
        )
        .withColumn(
            "dataset_name",
            lit("gold_sales_metrics")
        )
    )

    (
        result.write
        .mode("overwrite")
        .parquet(
            str(
                GOLD_PATH /
                "gold_sales_metrics"
            )
        )
    )

    logger.info(
        "gold_sales_metrics created"
    )


# ---------------------------------------------------
# Main
# ---------------------------------------------------

def main():

    spark = create_spark()

    build_customer_metrics(spark)

    build_product_metrics(spark)

    build_sales_metrics(spark)

    spark.stop()

    logger.info(
        "Gold Layer Completed Successfully"
    )


if __name__ == "__main__":
    main()