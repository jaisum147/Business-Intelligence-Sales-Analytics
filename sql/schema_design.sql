-- 1. Customer Dimension
CREATE TABLE dim_customer AS
SELECT DISTINCT
    customer_id,
    customer_name,
    segment
FROM staging_superstore;

-- 2. Product Dimension
CREATE TABLE dim_product AS
SELECT DISTINCT
    product_id,
    product_name,
    category,
    sub_category
FROM staging_superstore;

-- 3. Geography Dimension
CREATE TABLE dim_geography AS
SELECT DISTINCT
    country,
    city,
    state,
    postal_code,
    region
FROM staging_superstore;

-- 4. Sales Fact Table
CREATE TABLE fact_sales AS
SELECT
    row_id,
    order_id,
    order_date,
    ship_date,
    ship_mode,
    customer_id,
    product_id,
    country,
    city,
    state,
    postal_code,
    region,
    sales,
    quantity,
    discount,
    profit
FROM staging_superstore;