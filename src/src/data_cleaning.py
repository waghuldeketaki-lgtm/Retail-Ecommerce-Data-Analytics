# Retail & E-commerce Business Analytics
# File: data_cleaning.py

import pandas as pd
import numpy as np
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "dataset" / "retail_ecommerce_practice_dataset.csv"

OUTPUT_PATH = BASE_DIR / "outputs" / "cleaned_dataset.csv"

# Load Dataset
df = pd.read_csv(DATA_PATH)

print("Original Dataset Shape:", df.shape)

# Remove Duplicate Records
df.drop_duplicates(inplace=True)

# Convert Order Date
df["Order_Date"] = pd.to_datetime(
    df["Order_Date"], errors="coerce"
)

# Handle Incorrect Age
df.loc[
    (df["Customer_Age"] < 18) |
    (df["Customer_Age"] > 100),
    "Customer_Age"
] = np.nan

# Handle Incorrect Quantity
df.loc[df["Quantity"] <= 0, "Quantity"] = np.nan

# Handle Negative Prices
df.loc[df["Unit_Price"] <= 0, "Unit_Price"] = np.nan

# Standardize Text Columns
text_columns = [
    "Gender", "Region", "City",
    "Product_Category", "Product_Name",
    "Sales_Channel", "Payment_Method",
    "Order_Status", "Return_Flag",
    "Marketing_Campaign"
]

for col in text_columns:
    df[col] = df[col].str.strip().str.title()

# Fill Missing Numerical Values
numeric_columns = df.select_dtypes(
    include=np.number
).columns

for col in numeric_columns:
    df[col] = df[col].fillna(df[col].median())

# Fill Missing Categorical Values
categorical_columns = df.select_dtypes(
    include="object"
).columns

for col in categorical_columns:
    if df[col].isnull().any():
        df[col] = df[col].fillna(
            df[col].mode()[0]
        )

# Recalculate Sales Values
df["Gross_Sales"] = df["Quantity"] * df["Unit_Price"]

df["Discount_Amount"] = (
    df["Gross_Sales"] *
    df["Discount_Percentage"] / 100
)

df["Net_Sales"] = (
    df["Gross_Sales"] - df["Discount_Amount"]
)

# Save Cleaned Dataset
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(OUTPUT_PATH, index=False)

print("\nData Cleaning Completed!")
print("Final Dataset Shape:", df.shape)
print("Remaining Missing Values:", df.isnull().sum().sum())
print("Remaining Duplicates:", df.duplicated().sum())
print("Cleaned Dataset Saved Successfully!")
