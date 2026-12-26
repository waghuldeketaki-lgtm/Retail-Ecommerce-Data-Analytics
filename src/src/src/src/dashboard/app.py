# Retail & E-commerce Business Analytics
# File: app.py

import streamlit as st
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "outputs" / "cleaned_dataset.csv"

st.set_page_config(
    page_title="Retail Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("Retail & E-commerce Analytics Dashboard")

if not DATA_PATH.exists():
    st.error("Please run data_cleaning.py first.")
    st.stop()

df = pd.read_csv(DATA_PATH)

# Sidebar Filters
st.sidebar.header("Dashboard Filters")

regions = st.sidebar.multiselect(
    "Select Region",
    options=sorted(df["Region"].dropna().unique()),
    default=sorted(df["Region"].dropna().unique())
)

categories = st.sidebar.multiselect(
    "Select Product Category",
    options=sorted(df["Product_Category"].dropna().unique()),
    default=sorted(df["Product_Category"].dropna().unique())
)

filtered_df = df[
    (df["Region"].isin(regions)) &
    (df["Product_Category"].isin(categories))
]

# Business Metrics
col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Orders",
    filtered_df["Order_ID"].nunique()
)

col2.metric(
    "Total Revenue",
    f"₹{filtered_df['Net_Sales'].sum():,.2f}"
)

col3.metric(
    "Average Sales",
    f"₹{filtered_df['Net_Sales'].mean():,.2f}"
)

col4.metric(
    "Total Customers",
    filtered_df["Customer_ID"].nunique()
)

st.divider()

# Sales By Region
st.subheader("Sales By Region")

region_sales = filtered_df.groupby(
    "Region"
)["Net_Sales"].sum()

st.bar_chart(region_sales)

# Sales By Category
st.subheader("Sales By Product Category")

category_sales = filtered_df.groupby(
    "Product_Category"
)["Net_Sales"].sum()

st.bar_chart(category_sales)

# Dataset Preview
st.subheader("Dataset Preview")

st.dataframe(filtered_df.head(100), use_container_width=True)
