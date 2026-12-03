
import psycopg2
import pandas as pd
from getpass import getpass
from pathlib import Path

try:
    conn = psycopg2.connect(
        host="127.0.0.1",
        database="superstore_analytics",
        user="postgres",
        password=getpass("Enter PostgreSQL password: "),
        port="5432"
    )

    print("\nConnected to PostgreSQL!")

    # 1. Category Performance
    category_query = """
        SELECT
            p.category,
            ROUND(SUM(f.sales), 2) AS total_sales,
            ROUND(SUM(f.profit), 2) AS total_profit,
            ROUND(SUM(f.profit) / NULLIF(SUM(f.sales), 0) * 100, 2)
                AS profit_margin
        FROM fact_sales f
        JOIN dim_product p ON f.product_key = p.product_key
        GROUP BY p.category
        ORDER BY total_sales DESC;
    """

    # 2. Regional Performance
    region_query = """
        SELECT
            region,
            ROUND(SUM(sales), 2) AS total_sales,
            ROUND(SUM(profit), 2) AS total_profit
        FROM fact_sales
        GROUP BY region
        ORDER BY total_sales DESC;
    """

    # 3. Customer Segment Performance
    segment_query = """
        SELECT
            c.segment,
            ROUND(SUM(f.sales), 2) AS total_sales,
            ROUND(SUM(f.profit), 2) AS total_profit,
            COUNT(DISTINCT f.order_id) AS total_orders
        FROM fact_sales f
        JOIN dim_customer c ON f.customer_id = c.customer_id
        GROUP BY c.segment
        ORDER BY total_sales DESC;
    """

    category_df = pd.read_sql_query(category_query, conn)
    region_df = pd.read_sql_query(region_query, conn)
    segment_df = pd.read_sql_query(segment_query, conn)

    print("\n===== CATEGORY PERFORMANCE =====")
    print(category_df.to_string(index=False))

    print("\n===== REGIONAL PERFORMANCE =====")
    print(region_df.to_string(index=False))

    print("\n===== CUSTOMER SEGMENT PERFORMANCE =====")
    print(segment_df.to_string(index=False))

    # Save analysis reports
    output_dir = Path("analysis_reports")
    output_dir.mkdir(exist_ok=True)

    category_df.to_csv(output_dir / "category_performance.csv", index=False)
    region_df.to_csv(output_dir / "regional_performance.csv", index=False)
    segment_df.to_csv(output_dir / "segment_performance.csv", index=False)

    print("\nAnalysis reports saved successfully!")

    conn.close()
    print("Database connection closed.")

except Exception as e:
    print("\nError:", e)
