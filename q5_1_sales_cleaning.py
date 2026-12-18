# Name: Satvik
# Roll Number: RU-25-11301
# Unit: 5 (Pandas & Matplotlib)
# Question Number: 5.1 - End-to-End Sales Data Cleaning & Aggregation

import numpy as np
import pandas as pd

pd.set_option("display.width", 140)
pd.set_option("display.max_columns", 20)

rows = [
    (1001, "2026-01-05", "North", "Electronics", "Laptop", 3, 55000.0),
    (1002, "2026-01-07", "South", "Furniture", "Chair", 10, 3200.0),
    (1003, "2026-01-09", "East", "Electronics", "Phone", 5, 21000.0),
    (1004, "2026-01-12", "West", "Stationery", "Notebook", 120, 60.0),
    (1005, "2026-01-15", "North", "Furniture", "Desk", 4, 8500.0),
    (1006, "2026-01-18", "South", "Electronics", "Tablet", np.nan, 18000.0),
    (1007, "2026-01-20", "East", "Stationery", "Pen Pack", 200, 45.0),
    (1008, "2026-01-22", "West", None, "Monitor", 6, 12000.0),
    (1009, "2026-01-25", "North", "Electronics", "Phone", 8, 21000.0),
    (1010, "2026-01-27", None, "Furniture", "Chair", 7, 3200.0),
    (1011, "2026-02-01", "South", "Stationery", "Notebook", 90, np.nan),
    (1012, "2026-02-04", "East", "Electronics", "Laptop", 2, 55000.0),
    (1013, "2026-02-06", "West", "Furniture", "Desk", 3, 8500.0),
    (1014, "2026-02-09", "North", "Stationery", "Pen Pack", 150, 45.0),
    (1015, "2026-02-12", "South", "Electronics", "Monitor", 4, 12000.0),
    (1005, "2026-01-15", "North", "Furniture", "Desk", 4, 8500.0),   # duplicate
    (1012, "2026-02-04", "East", "Electronics", "Laptop", 2, 55000.0),  # duplicate
]
df = pd.DataFrame(rows, columns=["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"])
df["Date"] = pd.to_datetime(df["Date"])

print("RAW DATA:", df.shape)
print("Missing values:\n", df.isna().sum(), "\nDuplicates:", df.duplicated().sum())

# Clean
df = df.drop_duplicates().reset_index(drop=True)
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
# Price is imputed with the median of the SAME product (a Notebook should not get a laptop-level
# price); if a product has no known price at all, fall back to the overall column median.
df["Unit_Price"] = df["Unit_Price"].fillna(df.groupby("Product")["Unit_Price"].transform("median"))
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Category"] = df["Category"].fillna(df["Category"].mode()[0])
print("\nAFTER CLEANING:", df.shape, "| missing:", int(df.isna().sum().sum()))

# Series arithmetic with index alignment
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

# loc / iloc filtering
print("\nHigh-value orders (loc, Total_Sales > 100000):")
print(df.loc[df["Total_Sales"] > 100000, ["Order_ID", "Region", "Product", "Total_Sales"]])
print("\nFirst 3 rows, first 4 columns (iloc):")
print(df.iloc[:3, :4])

# Grouped summaries
print("\nBy Region:")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nBy Category:")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nDescribe:")
print(df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe())

df.to_csv("cleaned_sales.csv", index=False)
print("\nSaved cleaned_sales.csv")
