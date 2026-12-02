
import pandas as pd
from pathlib import Path

file_path = Path(__file__).resolve().parent.parent / "data" / "retail_sales.csv"
df = pd.read_csv(file_path)

print("\nFIRST FIVE ROWS:")
print(df.head())

print("\nDATASET SHAPE:")
print(df.shape)

print("\nDATASET INFORMATION:")
df.info()

print("\nSTATISTICAL SUMMARY:")
print(df.describe())

print("\nMISSING VALUES:")
print(df.isnull().sum())

print("\nTOTAL MISSING VALUES:")
print(df.isnull().sum().sum())

print("\nDUPLICATE ROWS:")
print(df.duplicated().sum())

df = df.dropna()
df = df.drop_duplicates()

print("\nDATASET AFTER CLEANING:")
print(df.shape)

category_revenue = df.groupby("category")["total_price"].sum()

print("\nTOTAL REVENUE BY CATEGORY:")
print(category_revenue)

sorted_data = df.sort_values(
    by=["category", "total_price"],
    ascending=[True, False]
)

print("\nDATA SORTED BY CATEGORY AND TOTAL PRICE:")
print(sorted_data[["category", "product_name", "total_price"]])

numeric_data = df.select_dtypes(include="number")
correlation_matrix = numeric_data.corr()

print("\nCORRELATION MATRIX:")
print(correlation_matrix)
