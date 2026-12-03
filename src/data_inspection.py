

import pandas as pd
import os

# ==========================================
# BUSINESS INTELLIGENCE PROJECT
# DATASET INSPECTION
# ==========================================

print("\n==========================================")
print("       SUPERSTORE DATASET INSPECTION")
print("==========================================")

# Define dataset path
file_path = os.path.join("dataset", "superstore.csv")

# Check whether dataset exists
if not os.path.exists(file_path):
    print("\nERROR: Dataset file not found!")
    print("Expected location:", file_path)
    raise SystemExit(1)

# Load dataset with Windows-compatible encoding
try:
    df = pd.read_csv(file_path, encoding="cp1252")
    print("\nDataset loaded successfully!")

except Exception as e:
    print("\nERROR WHILE LOADING DATASET:")
    print(e)
    raise SystemExit(1)


# 1. Dataset dimensions
print("\n========== DATASET SHAPE ==========")
print("Number of Rows:", df.shape[0])
print("Number of Columns:", df.shape[1])


# 2. First five records
print("\n========== FIRST FIVE RECORDS ==========")
print(df.head().to_string())


# 3. Column names
print("\n========== COLUMN NAMES ==========")
for column in df.columns:
    print(column)


# 4. Data types
print("\n========== DATA TYPES ==========")
print(df.dtypes)


# 5. Missing values
print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())


# 6. Duplicate records
print("\n========== DUPLICATE RECORDS ==========")
print("Total Duplicates:", df.duplicated().sum())


# 7. Statistical summary
print("\n========== STATISTICAL SUMMARY ==========")
print(df.describe(include="all").to_string())


# 8. Memory usage
print("\n========== MEMORY USAGE ==========")
print("Memory Used:", round(df.memory_usage(deep=True).sum() / 1024, 2), "KB")


# 9. Dataset information
print("\n========== DATASET INFORMATION ==========")
df.info()


print("\n==========================================")
print("       INSPECTION COMPLETED SUCCESSFULLY")
print("==========================================")
