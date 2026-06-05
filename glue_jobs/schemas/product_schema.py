from pyspark.sql.types import *

product_schema = StructType([
    StructField("product_id", IntegerType(), False),
    StructField("product_name", StringType(), True),
    StructField("category", StringType(), True),
    StructField("brand", StringType(), True),
    StructField("price", DoubleType(), True),
    StructField("stock", IntegerType(), True),
    StructField("ingestion_timestamp", TimestampType(), True)
])