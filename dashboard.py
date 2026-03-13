import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Sales Dashboard", layout="wide")

st.markdown(
"""
<style>
.main {
    background-color: #D8B4FE;
}
</style>
""",
unsafe_allow_html=True
)

st.title("📊 Interactive Sales & Revenue Dashboard")

# Load dataset
df = pd.read_csv("train.csv")

df["Order Date"] = pd.to_datetime(df["Order Date"], dayfirst=True)

# Sidebar Filters
st.sidebar.header("Dashboard Filters")

region = st.sidebar.multiselect(
    "Select Region",
    df["Region"].unique(),
    default=df["Region"].unique()
)

category = st.sidebar.multiselect(
    "Select Category",
    df["Category"].unique(),
    default=df["Category"].unique()
)

date_range = st.sidebar.date_input(
    "Select Date Range",
    [df["Order Date"].min(), df["Order Date"].max()]
)

df = df[
    (df["Region"].isin(region)) &
    (df["Category"].isin(category)) &
    (df["Order Date"] >= pd.to_datetime(date_range[0])) &
    (df["Order Date"] <= pd.to_datetime(date_range[1]))
]

# KPIs
total_sales = df["Sales"].sum()
orders = df["Order ID"].nunique()
customers = df["Customer ID"].nunique()

col1, col2, col3 = st.columns(3)

col1.metric("💰 Total Sales", f"${total_sales:,.0f}")
col2.metric("📦 Orders", orders)
col3.metric("👥 Customers", customers)

st.markdown("---")

# Monthly Sales Trend (Clean Professional Chart)

df["Month"] = df["Order Date"].dt.to_period("M").astype(str)

monthly_sales = df.groupby("Month")["Sales"].sum().reset_index()

fig1 = px.line(
    monthly_sales,
    x="Month",
    y="Sales",
    markers=True,
    title="Monthly Sales Trend",
    color_discrete_sequence=["#00C6FF"]
)

fig1.update_layout(
    template="plotly_white",
    hovermode="x unified"
)

st.plotly_chart(fig1, use_container_width=True)

# Region Sales Map Style Chart
region_sales = df.groupby("Region")["Sales"].sum().reset_index()

fig2 = px.treemap(
    region_sales,
    path=["Region"],
    values="Sales",
    title="Regional Sales Distribution"
)

st.plotly_chart(fig2, use_container_width=True)

# Category Distribution
category_sales = df.groupby("Category")["Sales"].sum().reset_index()

fig3 = px.sunburst(
    category_sales,
    path=["Category"],
    values="Sales",
    title="Category Sales Breakdown"
)

st.plotly_chart(fig3, use_container_width=True)

# Top Products
top_products = df.groupby("Product Name")["Sales"].sum().nlargest(10).reset_index()

fig4 = px.bar(
    top_products,
    x="Sales",
    y="Product Name",
    orientation="h",
    title="Top 10 Best Selling Products",
    color="Sales"
)

st.plotly_chart(fig4, use_container_width=True)

# Segment Sales
segment_sales = df.groupby("Segment")["Sales"].sum().reset_index()

fig5 = px.pie(
    segment_sales,
    values="Sales",
    names="Segment",
    hole=0.4,
    title="Customer Segment Contribution"
)

st.plotly_chart(fig5, use_container_width=True)

# Dataset Preview
st.subheader("📄 Dataset Preview")

st.dataframe(df)