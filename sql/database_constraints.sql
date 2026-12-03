-- PRIMARY KEYS
ALTER TABLE dim_customer
ADD PRIMARY KEY (customer_id);

ALTER TABLE fact_sales
ADD PRIMARY KEY (row_id);


-- PRODUCT RELATIONSHIP
ALTER TABLE fact_sales
ADD COLUMN product_key BIGINT;

UPDATE fact_sales f
SET product_key = p.product_key
FROM staging_superstore s
JOIN dim_product p
    ON s.product_id = p.product_id
    AND s.product_name = p.product_name
WHERE f.row_id = s.row_id;

ALTER TABLE fact_sales
ALTER COLUMN product_key SET NOT NULL;


-- FOREIGN KEYS
ALTER TABLE fact_sales
ADD CONSTRAINT fk_sales_product
FOREIGN KEY (product_key)
REFERENCES dim_product(product_key);

ALTER TABLE fact_sales
ADD CONSTRAINT fk_sales_customer
FOREIGN KEY (customer_id)
REFERENCES dim_customer(customer_id);


-- INDEXES
CREATE INDEX idx_sales_order_date
ON fact_sales(order_date);

CREATE INDEX idx_sales_region
ON fact_sales(region);

CREATE INDEX idx_sales_product
ON fact_sales(product_key);

CREATE INDEX idx_sales_customer
ON fact_sales(customer_id);


-- BUSINESS REPORTING VIEW
CREATE VIEW vw_sales_performance AS
SELECT
    p.category,
    f.region,
    ROUND(SUM(f.sales), 2) AS total_sales,
    ROUND(SUM(f.profit), 2) AS total_profit,
    ROUND(
        SUM(f.profit) / NULLIF(SUM(f.sales), 0) * 100, 2
    ) AS profit_margin
FROM fact_sales f
JOIN dim_product p
    ON f.product_key = p.product_key
GROUP BY p.category, f.region;