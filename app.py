import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime

# ---------------------- PAGE CONFIG ----------------------
st.set_page_config(
    page_title="Samsung Store Dubai — Sales Dashboard",
    page_icon="📱",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------- DATA LOADING ----------------------
DATA_PATH = "data/samsung_store_dubai_sales.csv"

@st.cache_data
def load_data(path):
    df = pd.read_csv(path)
    df["Order_Date"] = pd.to_datetime(df["Order_Date"])
    df["Month"] = df["Order_Date"].dt.strftime("%b %Y")
    return df

try:
    df = load_data(DATA_PATH)
except FileNotFoundError:
    st.error(
        f"Could not find data file at `{DATA_PATH}`. "
        "Please upload your own CSV below or place the file in the `data/` folder."
    )
    uploaded = st.file_uploader("Upload sales CSV", type="csv")
    if uploaded is not None:
        df = load_data(uploaded)
    else:
        st.stop()

# ---------------------- SIDEBAR FILTERS ----------------------
st.sidebar.title("📱 Samsung Store Dubai")
st.sidebar.markdown("Filter the sales data below:")

min_date, max_date = df["Order_Date"].min(), df["Order_Date"].max()
date_range = st.sidebar.date_input(
    "Order Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date,
)

products = st.sidebar.multiselect(
    "Product",
    options=sorted(df["Product_Name"].unique()),
    default=sorted(df["Product_Name"].unique()),
)

payments = st.sidebar.multiselect(
    "Payment Method",
    options=sorted(df["Payment_Method"].unique()),
    default=sorted(df["Payment_Method"].unique()),
)

# Apply filters
if isinstance(date_range, tuple) and len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date, end_date = min_date, max_date

mask = (
    (df["Order_Date"] >= pd.to_datetime(start_date))
    & (df["Order_Date"] <= pd.to_datetime(end_date))
    & (df["Product_Name"].isin(products))
    & (df["Payment_Method"].isin(payments))
)
filtered = df[mask]

# ---------------------- HEADER ----------------------
st.title("📱 Samsung Store Dubai — Sales Dashboard")
st.caption("A synthetic 3-month sales dataset for demo/analytics purposes.")

if filtered.empty:
    st.warning("No data matches the selected filters.")
    st.stop()

# ---------------------- KPI CARDS ----------------------
total_revenue = filtered["Total_Amount_AED"].sum()
total_orders = filtered["Order_ID"].nunique()
total_units = filtered["Quantity"].sum()
avg_order_value = total_revenue / total_orders if total_orders else 0

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Revenue (AED)", f"{total_revenue:,.0f}")
col2.metric("Total Orders", f"{total_orders:,}")
col3.metric("Units Sold", f"{total_units:,}")
col4.metric("Avg Order Value (AED)", f"{avg_order_value:,.0f}")

st.divider()

# ---------------------- CHARTS ----------------------
row1_col1, row1_col2 = st.columns(2)

with row1_col1:
    st.subheader("Revenue by Product")
    rev_by_product = (
        filtered.groupby("Product_Name")["Total_Amount_AED"]
        .sum()
        .sort_values(ascending=False)
        .reset_index()
    )
    fig1 = px.bar(
        rev_by_product,
        x="Total_Amount_AED",
        y="Product_Name",
        orientation="h",
        color="Total_Amount_AED",
        color_continuous_scale="Blues",
        labels={"Total_Amount_AED": "Revenue (AED)", "Product_Name": "Product"},
    )
    fig1.update_layout(showlegend=False, yaxis={"categoryorder": "total ascending"})
    st.plotly_chart(fig1, use_container_width=True)

with row1_col2:
    st.subheader("Orders by Payment Method")
    pay_counts = filtered["Payment_Method"].value_counts().reset_index()
    pay_counts.columns = ["Payment_Method", "Orders"]
    fig2 = px.pie(
        pay_counts,
        names="Payment_Method",
        values="Orders",
        hole=0.45,
    )
    st.plotly_chart(fig2, use_container_width=True)

row2_col1, row2_col2 = st.columns(2)

with row2_col1:
    st.subheader("Daily Revenue Trend")
    daily = (
        filtered.groupby(filtered["Order_Date"].dt.date)["Total_Amount_AED"]
        .sum()
        .reset_index()
    )
    fig3 = px.line(
        daily,
        x="Order_Date",
        y="Total_Amount_AED",
        markers=True,
        labels={"Order_Date": "Date", "Total_Amount_AED": "Revenue (AED)"},
    )
    st.plotly_chart(fig3, use_container_width=True)

with row2_col2:
    st.subheader("Monthly Revenue")
    monthly = (
        filtered.groupby("Month")["Total_Amount_AED"]
        .sum()
        .reindex(sorted(filtered["Month"].unique(), key=lambda m: datetime.strptime(m, "%b %Y")))
        .reset_index()
    )
    fig4 = px.bar(
        monthly,
        x="Month",
        y="Total_Amount_AED",
        color="Month",
        labels={"Total_Amount_AED": "Revenue (AED)"},
    )
    fig4.update_layout(showlegend=False)
    st.plotly_chart(fig4, use_container_width=True)

st.divider()

# ---------------------- DATA TABLE ----------------------
st.subheader("Detailed Order Data")
st.dataframe(
    filtered.sort_values("Order_Date").drop(columns=["Month"]),
    use_container_width=True,
    hide_index=True,
)

csv_download = filtered.drop(columns=["Month"]).to_csv(index=False).encode("utf-8")
st.download_button(
    "⬇️ Download Filtered Data as CSV",
    data=csv_download,
    file_name="samsung_dubai_filtered_sales.csv",
    mime="text/csv",
)

st.caption("Data is synthetic and generated for demonstration purposes only.")
