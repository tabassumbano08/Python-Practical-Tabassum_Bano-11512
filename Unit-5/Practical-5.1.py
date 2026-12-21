# Name : Tabassum Bano
# ERP-Id : RU-25-11512
# Unit : 05
# Question : 01



# Que : End-to-End Sales Data Cleaning & Aggregation

import pandas as pd
import numpy as np

# Step 1: Create Sales DataFrame
data = {
    "Order_ID": [101, 102, 103, 104, 105, 106, 107, 108,
                 109, 110, 111, 112, 113, 114, 115, 101, 102],
    "Date": ["2026-01-01", "2026-01-02", "2026-01-03",
             "2026-01-04", "2026-01-05", "2026-01-06",
             "2026-01-07", "2026-01-08", "2026-01-09",
             "2026-01-10", "2026-01-11", "2026-01-12",
             "2026-01-13", "2026-01-14", "2026-01-15",
             "2026-01-01", "2026-01-02"],
    "Region": ["North", "South", "East", "West", "North",
               "South", "East", "West", "North", "South",
               "East", "West", "North", "South", "East",
               "North", "South"],
    "Category": ["Electronics", "Clothing", "Food", "Electronics",
                 "Food", "Clothing", "Electronics", "Food",
                 "Clothing", "Electronics", "Food", "Clothing",
                 "Electronics", "Food", "Clothing",
                 "Electronics", "Clothing"],
    "Product": ["Laptop", "Shirt", "Rice", "Mobile", "Wheat",
                "Jeans", "Tablet", "Oil", "Shoes", "TV",
                "Sugar", "Jacket", "Mouse", "Milk", "Bag",
                "Laptop", "Shirt"],
    "Units_Sold": [5, 10, 20, np.nan, 15, 8, 6, 12,
                   9, 4, np.nan, 7, 11, 13, 5, 5, 10],
    "Unit_Price": [50000, 1000, 50, 15000, np.nan,
                   2000, 12000, 100, 800, 30000,
                   60, 2500, 500, 60, 900, 50000, 1000]
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)

# Step 2: Remove duplicate rows
df = df.drop_duplicates()

# Step 3: Handle missing values
df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

# Fill missing categorical values using mode
for col in ["Region", "Category", "Product"]:
    df[col] = df[col].fillna(df[col].mode()[0])

# Step 4: Calculate Total Sales using Series
units = df["Units_Sold"]
price = df["Unit_Price"]

df["Total_Sales"] = units * price

print("\nCleaned Data:")
print(df)

# Step 5: Select data using loc
print("\nUsing loc:")
print(df.loc[df["Region"] == "North"])

# Step 6: Select data using iloc
print("\nUsing iloc:")
print(df.iloc[0:5, 0:4])

# Step 7: Group by Region
print("\nRegion Wise Summary:")
print(df.groupby("Region").agg(
    Total_Sales=("Total_Sales", "sum"),
    Average_Sales=("Total_Sales", "mean"),
    Order_Count=("Order_ID", "count")
))

# Step 8: Group by Category
print("\nCategory Wise Summary:")
print(df.groupby("Category").agg(
    Total_Sales=("Total_Sales", "sum"),
    Average_Sales=("Total_Sales", "mean"),
    Order_Count=("Order_ID", "count")
))

# Step 9: Describe function
print("\nStatistical Summary:")
print(df.describe())

print("\nProgram Completed Successfully!")
