-- ==========================================
-- Create Database
-- ==========================================

CREATE DATABASE IF NOT EXISTS lakehouse_db;

-- ==========================================
-- Gold Customer Metrics
-- ==========================================

CREATE EXTERNAL TABLE IF NOT EXISTS lakehouse_db.gold_customer_metrics (

    customer_segment STRING,
    total_customers BIGINT,
    processing_timestamp TIMESTAMP,
    dataset_name STRING

)
STORED AS PARQUET
LOCATION 's3://aws-modern-data-lakehouse-dev/gold/gold_customer_metrics/';

-- ==========================================
-- Gold Product Metrics
-- ==========================================

CREATE EXTERNAL TABLE IF NOT EXISTS lakehouse_db.gold_product_metrics (

    category STRING,
    total_products BIGINT,
    avg_price DOUBLE,
    total_stock BIGINT,
    processing_timestamp TIMESTAMP,
    dataset_name STRING

)
STORED AS PARQUET
LOCATION 's3://aws-modern-data-lakehouse-dev/gold/gold_product_metrics/';

-- ==========================================
-- Gold Sales Metrics
-- ==========================================

CREATE EXTERNAL TABLE IF NOT EXISTS lakehouse_db.gold_sales_metrics (

    city STRING,
    total_orders BIGINT,
    total_revenue DOUBLE,
    avg_ticket DOUBLE,
    processing_timestamp TIMESTAMP,
    dataset_name STRING

)
STORED AS PARQUET
LOCATION 's3://aws-modern-data-lakehouse-dev/gold/gold_sales_metrics/';