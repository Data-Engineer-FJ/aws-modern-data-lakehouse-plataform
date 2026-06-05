-- Active: 1770130694603@@127.0.0.1@3306
-- ==========================================
-- Revenue by City
-- ==========================================

SELECT
    city,
    total_revenue
FROM lakehouse_db.gold_sales_metrics
ORDER BY total_revenue DESC;

-- ==========================================
-- Top Customer Segments
-- ==========================================

SELECT
    customer_segment,
    total_customers
FROM lakehouse_db.gold_customer_metrics
ORDER BY total_customers DESC;

-- ==========================================
-- Product Categories
-- ==========================================

SELECT
    category,
    avg_price,
    total_products
FROM lakehouse_db.gold_product_metrics
ORDER BY avg_price DESC;

-- ==========================================
-- Total Revenue
-- ==========================================

SELECT
    SUM(total_revenue) AS total_revenue
FROM lakehouse_db.gold_sales_metrics;

-- ==========================================
-- Average Ticket
-- ==========================================

SELECT
    AVG(avg_ticket) AS average_ticket
FROM lakehouse_db.gold_sales_metrics;

-- ==========================================
-- Top 5 Revenue Cities
-- ==========================================

SELECT
    city,
    total_revenue
FROM lakehouse_db.gold_sales_metrics
ORDER BY total_revenue DESC
LIMIT 5;

-- ==========================================
-- Top 5 Categories by Average Price
-- ==========================================

SELECT
    category,
    avg_price
FROM lakehouse_db.gold_product_metrics
ORDER BY avg_price DESC
LIMIT 5;

-- ==========================================
-- Customer Segment Distribution
-- ==========================================

SELECT
    customer_segment,
    total_customers
FROM lakehouse_db.gold_customer_metrics
ORDER BY total_customers DESC;

-- ==========================================
-- KPI Dashboard Summary
-- ==========================================

SELECT
    COUNT(*) AS total_cities,
    SUM(total_orders) AS total_orders,
    SUM(total_revenue) AS total_revenue,
    AVG(avg_ticket) AS avg_ticket
FROM lakehouse_db.gold_sales_metrics;