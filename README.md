# Business Intelligence & Sales Analytics

An end-to-end Business Intelligence project focused on retail sales analysis, database management, and data-driven business insights using Python, PostgreSQL, SQL, and Power BI.

## 1. Project Overview

This project analyzes a retail Superstore dataset to evaluate sales performance, profitability, customer segments, product categories, and regional trends.

The objective is to transform raw retail data into meaningful business insights through data cleaning, relational database design, SQL analysis, Python visualizations, and interactive Business Intelligence reporting.

## 2. Technology Stack

| Technology | Application |
|---|---|
| Python | Data processing and analysis |
| Pandas & NumPy | Data manipulation |
| Matplotlib | Data visualization |
| PostgreSQL | Relational database management |
| SQL | Business queries and analytics |
| Power BI | Interactive dashboard |
| Git & GitHub | Version control and project hosting |

## 3. Dataset

**Source:** [Superstore Sales Dataset – Kaggle](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final)

| Dataset Information | Value |
|---|---:|
| Total Records | 9,994 |
| Total Columns | 21 |
| Unique Orders | 5,009 |
| Unique Customers | 793 |
| Data Period | 2014–2017 |

## 4. Project Structure

```text
Business_Intelligence_Sales_Analytics/
│
├── dataset/
│   ├── superstore.csv
│   └── cleaned_superstore.csv
│
├── notebooks/
│
├── src/
│   ├── data_inspection.py
│   ├── data_quality_check.py
│   ├── data_cleaning.py
│   ├── sales_analysis.py
│   ├── database_connection.py
│   ├── database_analysis.py
│   └── create_visualizations.py
│
├── sql/
│   ├── sales_analysis.sql
│   ├── schema_design.sql
│   └── database_constraints.sql
│
├── analysis_reports/
│   ├── category_performance.csv
│   ├── regional_performance.csv
│   ├── segment_performance.csv
│   ├── category_sales.png
│   ├── regional_sales.png
│   └── monthly_sales_trend.png
│
├── dashboard/
├── screenshots/
│
├── README.md
├── requirements.txt
└── .gitignore
```

## 5. Data Cleaning & Quality Assessment

Performed data inspection and preprocessing using Python.

Activities:
- Checked missing values and duplicate records.
- Converted date columns into appropriate date formats.
- Standardized column names.
- Corrected data types.
- Validated numerical fields.
- Exported the cleaned dataset for PostgreSQL integration.

**Data Quality Results**

| Check | Result |
|---|---:|
| Total Records | 9,994 |
| Missing Values | 0 |
| Duplicate Rows | 0 |

## 6. PostgreSQL Database Design

Created a PostgreSQL database named `superstore_analytics`.

Implemented a relational analytical structure consisting of:

- `staging_superstore`
- `fact_sales`
- `dim_customer`
- `dim_product`
- `dim_geography`

Database operations included:
- Primary key implementation.
- Foreign key constraints.
- Database indexing.
- Product dimension key resolution.
- Analytical SQL queries.
- Creation of the `vw_sales_performance` view.

**Data modeling note:** A surrogate product key was introduced because some source product IDs were associated with multiple product names. This preserved all source product records.

## 7. SQL Business Analysis

SQL queries were developed to analyze:

- Product category performance.
- Regional sales and profitability.
- Monthly sales trends.
- Customer segment performance.
- Overall sales and profit metrics.

## 8. Python Business Analysis

Python was integrated directly with PostgreSQL using `psycopg2` and Pandas.

Analysis included:
- Category-wise sales and profit.
- Regional performance.
- Customer segment analysis.
- Automated CSV report generation.

## 9. Key Business Metrics

| Business Metric | Result |
|---|---:|
| Total Sales | $2,297,201.07 |
| Total Profit | $286,397.79 |
| Total Orders | 5,009 |
| Total Quantity Sold | 37,873 |
| Overall Profit Margin | 12.47% |

## 10. Key Business Insights

**1. Technology leads sales and profitability**

Technology generated approximately $836K in sales and $145K in profit, making it the strongest product category.

**2. Furniture has a profitability challenge**

Furniture generated approximately $742K in sales but achieved only around 2.49% profit margin.

**3. Consumer segment contributes the highest revenue**

Consumer customers generated approximately $1.16M in sales.

**4. Regional performance**

The West region generated the highest sales among the four geographical regions.

These findings highlight opportunities for pricing optimization, profitability improvement, and targeted business strategies.

## 11. Python Visualizations

Generated visual reports using Matplotlib:

- Sales by Product Category
- Sales by Region
- Monthly Sales Trend (2014–2017)

Visualizations are available in the `analysis_reports/` directory.

## 12. Power BI Dashboard

**Status: In Progress**

Planned dashboard components:

- Sales, profit, orders, quantity, and profit margin KPI cards.
- Category-wise performance charts.
- Regional sales analysis.
- Monthly sales trend.
- Customer segment analysis.
- Interactive slicers and filters.

The Power BI dashboard will be included in the `dashboard/` directory.

## 13. How to Run the Project

### Step 1: Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

### Step 2: Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure PostgreSQL

- Install PostgreSQL.
- Create the `superstore_analytics` database.
- Import the cleaned dataset.
- Execute the SQL schema, constraints, and analytical scripts in the appropriate order.

### Step 5: Run Python scripts

Execute the scripts from the project root:

```bash
python src/data_inspection.py
python src/data_quality_check.py
python src/data_cleaning.py
python src/sales_analysis.py
python src/database_connection.py
python src/database_analysis.py
python src/create_visualizations.py
```

**Note:** Configure database credentials locally. Never upload passwords or sensitive connection details to GitHub.

## 14. Project Objective

This project demonstrates practical experience in:

- Data cleaning and preprocessing.
- Relational database design.
- PostgreSQL and SQL analytics.
- Python-based business analysis.
- Data visualization.
- Business Intelligence reporting.

---

**Project Category:** Data Analytics | Business Intelligence | Database Management

**Status:** Power BI dashboard development in progress.