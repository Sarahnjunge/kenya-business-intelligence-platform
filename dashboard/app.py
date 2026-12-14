from pathlib import Path
import duckdb
import pandas as pd
import plotly.express as px
import streamlit as st
from src.config import DB_PATH
from src.metrics import repeat_customer_rate, cohort_retention, on_time_delivery_rate

st.set_page_config(page_title="Jirani Market | BI", page_icon="📊", layout="wide")
st.title("Jirani Market — Business Intelligence")
st.caption("Portfolio demonstration using the Brazilian Olist dataset. Not Kenyan market data.")

if not DB_PATH.exists():
    st.warning("Analytics warehouse not found. Add the Olist CSV files to data/raw/ and run `python -m src.pipeline`.")
    st.stop()

con = duckdb.connect(str(DB_PATH), read_only=True)
orders = con.execute("SELECT * FROM fact_orders").df()
con.close()

if orders.empty:
    st.error("The warehouse contains no order records.")
    st.stop()

orders["order_purchase_timestamp"] = pd.to_datetime(orders["order_purchase_timestamp"])
statuses = sorted(orders["order_status"].dropna().unique().tolist())
chosen = st.sidebar.multiselect("Order status", statuses, default=statuses)
filtered = orders[orders["order_status"].isin(chosen)].copy()

total_revenue = filtered["item_revenue"].sum()
order_count = filtered["order_id"].nunique()
customer_count = filtered["customer_unique_id"].nunique()
aov = total_revenue / order_count if order_count else 0

c1, c2, c3, c4 = st.columns(4)
c1.metric("Item revenue", f"{total_revenue:,.0f}")
c2.metric("Orders", f"{order_count:,}")
c3.metric("Customers", f"{customer_count:,}")
c4.metric("Average order value", f"{aov:,.2f}")

st.info("Revenue is the sum of item prices. It is not profit. This source does not include full cost or marketing data, so profit, contribution margin and CAC are not calculated.")

monthly = (filtered.dropna(subset=["order_purchase_timestamp"])
           .assign(month=lambda x: x["order_purchase_timestamp"].dt.to_period("M").astype(str))
           .groupby("month", as_index=False)
           .agg(item_revenue=("item_revenue", "sum"), orders=("order_id", "nunique")))
left, right = st.columns(2)
with left:
    st.subheader("Monthly item revenue")
    if not monthly.empty:
        st.plotly_chart(px.line(monthly, x="month", y="item_revenue", markers=True), use_container_width=True)
with right:
    st.subheader("Monthly order volume")
    if not monthly.empty:
        st.plotly_chart(px.bar(monthly, x="month", y="orders"), use_container_width=True)

st.subheader("Customer retention")
retention = cohort_retention(filtered)
if not retention.empty:
    display = retention.copy()
    display.index = display.index.astype(str)
    st.dataframe(display.style.format("{:.0%}"), use_container_width=True)
else:
    st.write("Not enough valid customer/order data to calculate cohorts.")

m1, m2 = st.columns(2)
with m1:
    st.metric("Repeat customer rate", f"{repeat_customer_rate(filtered):.1%}")
with m2:
    st.metric("On-time delivery rate", f"{on_time_delivery_rate(filtered):.1%}")

st.subheader("Order status")
status_counts = filtered["order_status"].value_counts().rename_axis("status").reset_index(name="orders")
st.plotly_chart(px.bar(status_counts, x="status", y="orders"), use_container_width=True)

st.subheader("Explore order-level data")
st.dataframe(filtered.head(500), use_container_width=True)
st.download_button("Download filtered order table (CSV)", filtered.to_csv(index=False), "jirani_orders.csv", "text/csv")
