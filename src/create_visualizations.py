
import psycopg2
import pandas as pd
import matplotlib.pyplot as plt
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

    output_dir = Path("analysis_reports")
    output_dir.mkdir(exist_ok=True)

    # Category sales
    category_query = """
        SELECT p.category, SUM(f.sales) AS total_sales
        FROM fact_sales f
        JOIN dim_product p ON f.product_key = p.product_key
        GROUP BY p.category
        ORDER BY total_sales DESC;
    """

    category_df = pd.read_sql_query(category_query, conn)

    plt.figure(figsize=(9, 5))
    plt.bar(category_df["category"], category_df["total_sales"])
    plt.title("Sales by Product Category")
    plt.xlabel("Category")
    plt.ylabel("Total Sales ($)")
    plt.tight_layout()
    plt.savefig(output_dir / "category_sales.png", dpi=300)
    plt.close()

    # Regional sales
    region_query = """
        SELECT region, SUM(sales) AS total_sales
        FROM fact_sales
        GROUP BY region
        ORDER BY total_sales DESC;
    """

    region_df = pd.read_sql_query(region_query, conn)

    plt.figure(figsize=(9, 5))
    plt.bar(region_df["region"], region_df["total_sales"])
    plt.title("Sales by Region")
    plt.xlabel("Region")
    plt.ylabel("Total Sales ($)")
    plt.tight_layout()
    plt.savefig(output_dir / "regional_sales.png", dpi=300)
    plt.close()

    # Monthly sales trend
    monthly_query = """
        SELECT
            DATE_TRUNC('month', order_date) AS month,
            SUM(sales) AS total_sales
        FROM fact_sales
        GROUP BY DATE_TRUNC('month', order_date)
        ORDER BY month;
    """

    monthly_df = pd.read_sql_query(monthly_query, conn)

    plt.figure(figsize=(12, 5))
    plt.plot(monthly_df["month"], monthly_df["total_sales"])
    plt.title("Monthly Sales Trend (2014–2017)")
    plt.xlabel("Month")
    plt.ylabel("Total Sales ($)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(output_dir / "monthly_sales_trend.png", dpi=300)
    plt.close()

    conn.close()

    print("\n===== VISUALIZATION COMPLETED =====")
    print("1. category_sales.png")
    print("2. regional_sales.png")
    print("3. monthly_sales_trend.png")
    print("\nSaved in analysis_reports/")

except Exception as e:
    print("Error:", e)
