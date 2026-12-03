
import pandas as pd

# Load dataset
df = pd.read_csv("dataset/superstore.csv", encoding="cp1252")

# =====================================
# 1. CATEGORY PERFORMANCE
# =====================================

category_analysis = df.groupby("Category").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Units_Sold=("Quantity", "sum")
).reset_index()

category_analysis["Profit_Margin"] = (
    category_analysis["Total_Profit"] /
    category_analysis["Total_Sales"] * 100
)

print("\n===== CATEGORY PERFORMANCE =====")
print(category_analysis.round(2).to_string(index=False))


# =====================================
# 2. CUSTOMER SEGMENT PERFORMANCE
# =====================================

segment_analysis = df.groupby("Segment").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Orders=("Order ID", "nunique")
).reset_index()

print("\n===== CUSTOMER SEGMENT PERFORMANCE =====")
print(segment_analysis.round(2).to_string(index=False))


# =====================================
# 3. OVERALL BUSINESS PERFORMANCE
# =====================================

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()

print("\n===== OVERALL PERFORMANCE =====")
print(f"Revenue: ${total_sales:,.2f}")
print(f"Profit: ${total_profit:,.2f}")
print(f"Profit Margin: {(total_profit/total_sales)*100:.2f}%")


print("\n===== ANALYSIS COMPLETED =====")
