# Retail & E-commerce Business Analytics
# File: data_loading.py

import pandas as pd
from pathlib import Path

# Load Dataset
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "dataset" / "retail_ecommerce_practice_dataset.csv"

df = pd.read_csv(DATA_PATH)

# Display Dataset
print("Dataset Loaded Successfully!")

print("\nDataset Shape:")
print(df.shape)

print("\nFirst Five Records:")
print(df.head())

print("\nDataset Information:")
df.info()

print("\nColumn Names:")
print(df.columns.tolist())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

print("\nStatistical Summary:")
print(df.describe())
