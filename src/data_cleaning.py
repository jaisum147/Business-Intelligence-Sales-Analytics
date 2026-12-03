import pandas as pd
from pathlib import Path

# Load dataset
df = pd.read_csv("dataset/superstore.csv", encoding="cp1252")

# Convert date columns
df["Order Date"] = pd.to_datetime(df["Order Date"], format="%m/%d/%Y")
df["Ship Date"] = pd.to_datetime(df["Ship Date"], format="%m/%d/%Y")

# Convert Postal Code to string
df["Postal Code"] = df["Postal Code"].astype("Int64").astype(str)

# Standardize column names
df.columns = (
    df.columns.str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

# Validate data
assert df.isnull().sum().sum() == 0, "Missing values found!"
assert not df.duplicated().any(), "Duplicate rows found!"
assert (df["sales"] >= 0).all(), "Invalid sales values found!"
assert (df["quantity"] > 0).all(), "Invalid quantity values found!"
assert (df["ship_date"] >= df["order_date"]).all(), "Invalid shipping dates!"

# Save cleaned dataset
output_path = Path("dataset/cleaned_superstore.csv")
df.to_csv(output_path, index=False)

print("===== DATA CLEANING COMPLETED =====")
print("Records:", len(df))
print("Columns:", len(df.columns))
print("Missing Values:", df.isnull().sum().sum())
print("Duplicate Rows:", df.duplicated().sum())
print("Saved to:", output_path)