resource "aws_glue_catalog_database" "lakehouse" {

  name        = "lakehouse_db"
  description = "AWS Modern Data Lakehouse Catalog"

}

resource "aws_glue_catalog_table" "gold_sales_metrics" {

  name          = "gold_sales_metrics"
  database_name = aws_glue_catalog_database.lakehouse.name

  table_type = "EXTERNAL_TABLE"

  parameters = {
    classification = "parquet"
  }

  storage_descriptor {

    location      = "s3://${aws_s3_bucket.data_lake.bucket}/gold/gold_sales_metrics/"
    input_format  = "org.apache.hadoop.hive.ql.io.parquet.MapredParquetInputFormat"
    output_format = "org.apache.hadoop.hive.ql.io.parquet.MapredParquetOutputFormat"

    ser_de_info {
      serialization_library = "org.apache.hadoop.hive.ql.io.parquet.serde.ParquetHiveSerDe"
    }

    columns {
      name = "city"
      type = "string"
    }

    columns {
      name = "total_orders"
      type = "bigint"
    }

    columns {
      name = "total_revenue"
      type = "double"
    }

    columns {
      name = "avg_ticket"
      type = "double"
    }

    columns {
      name = "processing_timestamp"
      type = "timestamp"
    }

    columns {
      name = "dataset_name"
      type = "string"
    }
  }
}

resource "aws_glue_catalog_table" "gold_customer_metrics" {

  name          = "gold_customer_metrics"
  database_name = aws_glue_catalog_database.lakehouse.name

  table_type = "EXTERNAL_TABLE"

  parameters = {
    classification = "parquet"
  }

  storage_descriptor {

    location      = "s3://${aws_s3_bucket.data_lake.bucket}/gold/gold_customer_metrics/"
    input_format  = "org.apache.hadoop.hive.ql.io.parquet.MapredParquetInputFormat"
    output_format = "org.apache.hadoop.hive.ql.io.parquet.MapredParquetOutputFormat"

    ser_de_info {
      serialization_library = "org.apache.hadoop.hive.ql.io.parquet.serde.ParquetHiveSerDe"
    }

    columns {
      name = "customer_segment"
      type = "string"
    }

    columns {
      name = "total_customers"
      type = "bigint"
    }

    columns {
      name = "processing_timestamp"
      type = "timestamp"
    }

    columns {
      name = "dataset_name"
      type = "string"
    }
  }
}

resource "aws_glue_catalog_table" "gold_product_metrics" {

  name          = "gold_product_metrics"
  database_name = aws_glue_catalog_database.lakehouse.name

  table_type = "EXTERNAL_TABLE"

  parameters = {
    classification = "parquet"
  }

  storage_descriptor {

    location      = "s3://${aws_s3_bucket.data_lake.bucket}/gold/gold_product_metrics/"
    input_format  = "org.apache.hadoop.hive.ql.io.parquet.MapredParquetInputFormat"
    output_format = "org.apache.hadoop.hive.ql.io.parquet.MapredParquetOutputFormat"

    ser_de_info {
      serialization_library = "org.apache.hadoop.hive.ql.io.parquet.serde.ParquetHiveSerDe"
    }

    columns {
      name = "category"
      type = "string"
    }

    columns {
      name = "total_products"
      type = "bigint"
    }

    columns {
      name = "avg_price"
      type = "double"
    }

    columns {
      name = "total_stock"
      type = "bigint"
    }

    columns {
      name = "processing_timestamp"
      type = "timestamp"
    }

    columns {
      name = "dataset_name"
      type = "string"
    }
  }
}