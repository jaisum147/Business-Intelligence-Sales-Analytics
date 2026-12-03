
import pandas as pd

# Load dataset
df = pd.read_csv("dataset/superstore.csv", encoding="cp1252")

print("\n===== DATA QUALITY REPORT =====")

print(f"Total Records: {len(df)}")
print(f"Total Columns: {len(df.columns)}")
print(f"Missing Values: {df.isnull().sum().sum()}")
print(f"Duplicate Rows: {df.duplicated().sum()}")

print("\n===== BUSINESS SUMMARY =====")

print(f"Total Sales: ${df['Sales'].sum():,.2f}")
print(f"Total Profit: ${df['Profit'].sum():,.2f}")
print(f"Total Quantity: {df['Quantity'].sum():,}")
print(f"Unique Orders: {df['Order ID'].nunique():,}")
print(f"Unique Customers: {df['Customer ID'].nunique():,}")

print("\n===== DATE INFORMATION =====")

df["Order Date"] = pd.to_datetime(
    df["Order Date"], format="%m/%d/%Y"
)

print("Start Date:", df["Order Date"].min().date())
print("End Date:", df["Order Date"].max().date())

print("\n===== QUALITY CHECK COMPLETED =====")
