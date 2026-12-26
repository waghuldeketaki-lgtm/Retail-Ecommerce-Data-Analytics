# Retail & E-commerce Business Analytics
# File: eda.py

import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "outputs" / "cleaned_dataset.csv"

df = pd.read_csv(DATA_PATH)

# Basic Analysis
print("Total Orders:", df["Order_ID"].nunique())

print("\nTotal Sales:")
print(df["Net_Sales"].sum())

print("\nAverage Order Value:")
print(df["Net_Sales"].mean())

print("\nSales By Region:")
print(
    df.groupby("Region")["Net_Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nSales By Category:")
print(
    df.groupby("Product_Category")["Net_Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nPayment Method Analysis:")
print(df["Payment_Method"].value_counts())

print("\nOrder Status Analysis:")
print(df["Order_Status"].value_counts())
