# Retail & E-commerce Business Analytics
# File: visualization.py

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "outputs" / "cleaned_dataset.csv"
CHART_DIR = BASE_DIR / "outputs" / "charts"

CHART_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA_PATH)

sns.set_theme(style="whitegrid")

# 1. Sales By Region
plt.figure(figsize=(9, 5))

region_sales = df.groupby("Region")["Net_Sales"].sum()

sns.barplot(
    x=region_sales.index,
    y=region_sales.values
)

plt.title("Total Sales By Region")
plt.xlabel("Region")
plt.ylabel("Net Sales")
plt.tight_layout()

plt.savefig(CHART_DIR / "sales_by_region.png")
plt.show()

# 2. Sales By Product Category
plt.figure(figsize=(10, 5))

category_sales = df.groupby(
    "Product_Category"
)["Net_Sales"].sum()

sns.barplot(
    x=category_sales.index,
    y=category_sales.values
)

plt.title("Sales By Product Category")
plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig(CHART_DIR / "sales_by_category.png")
plt.show()

# 3. Payment Method Distribution
plt.figure(figsize=(8, 5))

df["Payment_Method"].value_counts().plot(
    kind="pie",
    autopct="%1.1f%%"
)

plt.title("Payment Method Distribution")
plt.ylabel("")
plt.tight_layout()

plt.savefig(CHART_DIR / "payment_methods.png")
plt.show()

# 4. Customer Age Distribution
plt.figure(figsize=(8, 5))

sns.histplot(
    df["Customer_Age"],
    bins=20,
    kde=True
)

plt.title("Customer Age Distribution")
plt.xlabel("Customer Age")
plt.tight_layout()

plt.savefig(CHART_DIR / "customer_age.png")
plt.show()

print("All Charts Generated Successfully!")
