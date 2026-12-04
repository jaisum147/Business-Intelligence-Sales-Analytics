# Business Intelligence & Sales Analytics

An end-to-end Business Intelligence and Sales Analytics project using Python, PostgreSQL, SQL, and Power BI to analyze retail sales data, identify business trends, and generate actionable insights.

## Project Overview

This project analyzes the Superstore retail dataset containing 9,994 sales records across different product categories, customer segments, and geographical regions.

The objective is to transform raw sales data into meaningful business insights through data cleaning, database management, SQL analysis, Python visualization, and an interactive Power BI dashboard.

## Technology Stack

- **Programming:** Python
- **Database:** PostgreSQL
- **Query Language:** SQL
- **Data Analysis:** Pandas, NumPy
- **Data Visualization:** Matplotlib, Seaborn
- **Business Intelligence:** Power BI
- **Version Control:** Git and GitHub

## Dataset

**Dataset:** Superstore Sales Dataset

**Source:** [Kaggle – Superstore Dataset](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final)

- Total Records: 9,994
- Total Columns: 21
- Time Period: 2014–2017
- Missing Values: 0
- Duplicate Records: 0

## Project Structure

```text
Business_Intelligence_Sales_Analytics/
│
├── dataset/
│   ├── superstore.csv
│   └── cleaned_superstore.csv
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
│   └── Business_Intelligence_Sales_Analytics.pbix
│
├── screenshots/
│   ├── power_bi_dashboard.png
│   ├── power_bi_dashboard1.png
│   ├── power_bi_dashboard2.png
│   ├── power_bi_dashboard3.png
│   └── power_bi_dashboard4.png
│
├── README.md
├── requirements.txt
└── .gitignore
```

## Data Cleaning and Quality Analysis

The dataset was inspected and cleaned using Python and Pandas.

Key activities:
- Dataset inspection and structural analysis.
- Missing-value verification.
- Duplicate-record detection.
- Data type validation.
- Date and numerical data processing.
- Exporting the cleaned dataset for database analysis.

## Database Design – PostgreSQL

PostgreSQL was used to store and analyze the cleaned retail sales data.

The database includes:

- `staging_superstore` – Original cleaned dataset.
- `fact_sales` – Sales transaction records.
- `dim_customer` – Customer information.
- `dim_product` – Product information.
- `dim_geography` – Geographical information.

Additional database features:
- Primary key implementation.
- Foreign key relationships.
- Database constraints.
- Indexing for analytical queries.
- Analytical SQL views.

## SQL Analysis

SQL queries were developed to analyze:

- Sales and profit by product category.
- Regional sales performance.
- Monthly sales trends.
- Customer segment performance.
- Overall business performance.

## Python Analysis and Visualization

Python was used for data analysis, database connectivity, reporting, and visualization.

Key activities:
- Connecting Python to PostgreSQL.
- Extracting data using SQL queries.
- Performing category, regional, and segment analysis.
- Generating analytical CSV reports.
- Creating sales performance visualizations.

## Key Business Metrics

| Metric | Result |
|---|---:|
| Total Sales | $2,297,201.07 |
| Total Profit | $286,397.79 |
| Total Orders | 5,009 |
| Total Quantity Sold | 37,873 |
| Profit Margin | 12.47% |
| Unique Customers | 793 |

## Key Business Insights

**1. Product Category Performance**

- Technology generated the highest sales and profit.
- Office Supplies demonstrated strong profitability.
- Furniture generated substantial sales but had a relatively low profit margin of approximately 2.49%.

**2. Regional Performance**

- West was the highest-performing region by sales.
- East was the second-highest-performing region.
- South recorded the lowest overall sales.

**3. Customer Segment Analysis**

- Consumer customers contributed the largest share of total sales.
- Corporate and Home Office segments also contributed significantly to revenue.

**4. Business Recommendation**

Furniture profitability should be investigated to identify opportunities for improving pricing, discount strategies, and cost efficiency.

## Power BI Dashboard

An interactive Power BI dashboard was developed to provide a visual overview of business performance.

### Dashboard Features

- KPI Cards: Total Sales, Total Profit, Total Orders, Total Quantity, and Profit Margin.
- Regional Sales Distribution.
- Category-wise Revenue Performance.
- Category-wise Profitability.
- Interactive slicers for:
  - Region
  - Product Category
  - Customer Segment
  - Ship Mode
  - Order Date

### Dashboard Preview

![Power BI Sales Analytics Dashboard](screenshots/power_bi_dashboard.png)

### Power BI Report

The complete Power BI report is available here:

`dashboard/Business_Intelligence_Sales_Analytics.pbix`

## How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/jaisum147/Business-Intelligence-Sales-Analytics.git
```

### 2. Navigate to the Project Directory

```bash
cd Business-Intelligence-Sales-Analytics
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure PostgreSQL

Install PostgreSQL and create a database named:

```sql
CREATE DATABASE superstore_analytics;
```

Create the database tables using the SQL scripts and import the cleaned dataset into the staging table.

Configure your local database connection in `src/database_connection.py`. Enter your own PostgreSQL credentials when prompted; do not commit passwords to GitHub.

### 7. Run Python Scripts

```bash
python src/data_inspection.py
```

```bash
python src/data_quality_check.py
```

```bash
python src/data_cleaning.py
```

```bash
python src/sales_analysis.py
```

Run the database analysis and visualization scripts after setting up the PostgreSQL database:

```bash
python src/database_analysis.py
```

```bash
python src/create_visualizations.py
```

## Project Objective

This project demonstrates practical skills in data analysis, relational database design, SQL querying, Python programming, data visualization, and business intelligence.

It showcases an end-to-end analytical workflow, from raw data processing to business insights and interactive dashboard development.

---

**Author:** Jaisum Brahma

**GitHub:** [jaisum147](https://github.com/jaisum147)