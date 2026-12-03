import psycopg2
import pandas as pd
from getpass import getpass

try:
    # Ask for PostgreSQL password
    db_password = getpass("Enter PostgreSQL password: ")

    # Connect to database
    conn = psycopg2.connect(
        host="127.0.0.1",
        database="superstore_analytics",
        user="postgres",
        password=db_password,
        port="5432"
    )

    print("\nPostgreSQL Connected Successfully!")

    # Fetch business summary
    query = """
        SELECT
            COUNT(*) AS total_records,
            ROUND(SUM(sales), 2) AS total_sales,
            ROUND(SUM(profit), 2) AS total_profit,
            COUNT(DISTINCT order_id) AS unique_orders
        FROM fact_sales;
    """

    df = pd.read_sql_query(query, conn)

    print("\n===== BUSINESS SUMMARY =====")
    print(df.to_string(index=False))

    conn.close()
    print("\nDatabase Connection Closed.")

except Exception as e:
    print("\nDatabase Error:", e)