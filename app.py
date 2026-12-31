
import streamlit as st
import pandas as pd
import plotly.express as px
import joblib

st.set_page_config(
    page_title="Business Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Business Sales Analysis and Prediction Dashboard")
st.write("Interactive dashboard for analysing Superstore sales.")

# Load dataset
df = pd.read_csv("cleaned_superstore_data.csv")

# Sidebar filters
st.sidebar.header("Dashboard Filters")

regions = st.sidebar.multiselect(
    "Select Region",
    options=sorted(df["Region"].dropna().unique()),
    default=sorted(df["Region"].dropna().unique())
)

categories = st.sidebar.multiselect(
    "Select Category",
    options=sorted(df["Category"].dropna().unique()),
    default=sorted(df["Category"].dropna().unique())
)

filtered_df = df[
    (df["Region"].isin(regions)) &
    (df["Category"].isin(categories))
]

# KPI metrics
total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = filtered_df["Order ID"].nunique()
total_customers = filtered_df["Customer ID"].nunique()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Sales", f"${total_sales:,.2f}")
col2.metric("Total Profit", f"${total_profit:,.2f}")
col3.metric("Total Orders", total_orders)
col4.metric("Total Customers", total_customers)

st.divider()

# Sales by category
st.subheader("Sales by Category")

category_sales = (
    filtered_df.groupby("Category", as_index=False)["Sales"].sum()
)

fig1 = px.bar(
    category_sales,
    x="Category",
    y="Sales",
    color="Category",
    title="Category-wise Sales"
)

st.plotly_chart(fig1, use_container_width=True)

# Sales by region
st.subheader("Sales by Region")

region_sales = (
    filtered_df.groupby("Region", as_index=False)["Sales"].sum()
)

fig2 = px.pie(
    region_sales,
    names="Region",
    values="Sales",
    title="Regional Sales Distribution"
)

st.plotly_chart(fig2, use_container_width=True)

# Monthly sales trend
st.subheader("Monthly Sales Trend")

filtered_df["Order Date"] = pd.to_datetime(
    filtered_df["Order Date"], errors="coerce"
)

monthly_sales = (
    filtered_df.dropna(subset=["Order Date"])
    .set_index("Order Date")
    .resample("ME")["Sales"]
    .sum()
    .reset_index()
)

fig3 = px.line(
    monthly_sales,
    x="Order Date",
    y="Sales",
    markers=True,
    title="Monthly Sales Performance"
)

st.plotly_chart(fig3, use_container_width=True)

# Top products
st.subheader("Top 10 Products")

top_products = (
    filtered_df.groupby("Product Name")["Sales"]
    .sum()
    .nlargest(10)
    .reset_index()
)

fig4 = px.bar(
    top_products,
    x="Sales",
    y="Product Name",
    orientation="h",
    title="Top 10 Products by Sales"
)

st.plotly_chart(fig4, use_container_width=True)

# Dataset preview
st.subheader("Sales Dataset")
st.dataframe(filtered_df, use_container_width=True)

# Download filtered data
csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    "Download Filtered Dataset",
    data=csv,
    file_name="filtered_superstore_data.csv",
    mime="text/csv"
)

st.success("Business Analytics Dashboard Loaded Successfully!")
