# Name: Vikash Kumar
# Roll Number / ERP: RU-25-11597
# Unit: 5
# Question Number: 5.1


import pandas as pd
import numpy as np

data = [
    [1001, "2026-01-01", "North", "Electronics", "Mouse", 2, 500],
    [1002, "2026-01-02", "South", "Furniture", "Chair", 1, 2500],
    [1003, "2026-01-03", "East", "Electronics", "Keyboard", 3, 800],
    [1004, "2026-01-04", "West", "Stationery", "Notebook", 10, 50],
    [1005, "2026-01-05", "North", "Furniture", "Table", 1, 5000],
    [1006, "2026-01-06", "South", "Electronics", "Monitor", 2, 7000],
    [1007, "2026-01-07", "East", "Stationery", "Pen", 20, 10],
    [1008, "2026-01-08", "West", "Electronics", "USB", 5, 300],
    [1009, "2026-01-09", "North", "Furniture", "Shelf", 2, 1800],
    [1010, "2026-01-10", "South", "Stationery", "File", 5, 40],
    [1011, "2026-01-11", "East", "Electronics", "Mouse", np.nan, 500],
    [1012, "2026-01-12", "West", "Furniture", "Chair", 2, np.nan],
    [1013, "2026-01-13", "North", "Stationery", "Notebook", 8, 50],
    [1014, "2026-01-14", "South", "Electronics", "Keyboard", 2, 800],
    [1015, "2026-01-15", "East", "Furniture", "Table", 1, 5000],
]
columns = ["Order_ID", "Date", "Region", "Category", "Product",
           "Units_Sold", "Unit_Price"]
df = pd.DataFrame(data, columns=columns)
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)  # Add 2 duplicates.

print("Original data shape:", df.shape)
df = df.drop_duplicates()
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Category"] = df["Category"].fillna(df["Category"].mode()[0])

# Series arithmetic: aligned Series are multiplied by matching index.
units = df["Units_Sold"]
prices = df["Unit_Price"]
df["Total_Sales"] = units * prices

print("\nCleaned data:")
print(df.to_string(index=False))
print("\nLOC (first 5 rows):")
print(df.loc[df["Total_Sales"] > 1000, ["Order_ID", "Product", "Total_Sales"]])
print("\nILOC (first 5 rows):")
print(df.iloc[:5])

print("\nGrouped by Region:")
print(df.groupby("Region").agg(
    sales_sum=("Total_Sales", "sum"),
    sales_mean=("Total_Sales", "mean"),
    order_count=("Order_ID", "count")
))
print("\nGrouped by Category:")
print(df.groupby("Category").agg(
    sales_sum=("Total_Sales", "sum"),
    sales_mean=("Total_Sales", "mean"),
    order_count=("Order_ID", "count")
))
print("\nDescribe:")
print(df.describe(include="all").to_string())

df.to_csv("cleaned_sales.csv", index=False)
print("\nSaved cleaned_sales.csv")
