-- 1. Category Performance
SELECT
    category,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(SUM(profit) / SUM(sales) * 100, 2) AS profit_margin
FROM staging_superstore
GROUP BY category
ORDER BY total_sales DESC;


-- 2. Regional Performance
SELECT
    region,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit
FROM staging_superstore
GROUP BY region
ORDER BY total_sales DESC;


-- 3. Monthly Sales Trends
SELECT
    DATE_TRUNC('month', order_date)::DATE AS month,
    ROUND(SUM(sales), 2) AS monthly_sales,
    ROUND(SUM(profit), 2) AS monthly_profit
FROM staging_superstore
GROUP BY month
ORDER BY month;