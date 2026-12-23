from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Retail Sales Intelligence", layout="wide")
st.title("Retail Sales Intelligence Dashboard")
st.caption("Explore revenue, profitability and product performance using a reproducible sample dataset.")

path = Path("data/sales.csv")
if not path.exists():
    st.warning("Dataset not found. Run: python generate_data.py")
    st.stop()

df = pd.read_csv(path, parse_dates=["order_date"])
regions = st.sidebar.multiselect("Region", sorted(df.region.unique()), default=sorted(df.region.unique()))
categories = st.sidebar.multiselect("Category", sorted(df.category.unique()), default=sorted(df.category.unique()))
date_range = st.sidebar.date_input("Order date range", [df.order_date.min().date(), df.order_date.max().date()])

filtered = df[df.region.isin(regions) & df.category.isin(categories)]
if isinstance(date_range, (list, tuple)) and len(date_range) == 2:
    filtered = filtered[filtered.order_date.dt.date.between(date_range[0], date_range[1])]

if filtered.empty:
    st.info("No records match these filters.")
    st.stop()

revenue = filtered.revenue.sum()
profit = filtered.profit.sum()
orders = filtered.order_id.nunique()
margin = profit / revenue if revenue else 0
a,b,c,d = st.columns(4)
a.metric("Revenue", f"${revenue:,.0f}")
b.metric("Profit", f"${profit:,.0f}")
c.metric("Orders", f"{orders:,}")
d.metric("Profit margin", f"{margin:.1%}")

monthly = filtered.assign(month=filtered.order_date.dt.to_period("M").astype(str)).groupby("month", as_index=False)[["revenue","profit"]].sum()
left,right = st.columns(2)
left.plotly_chart(px.line(monthly, x="month", y=["revenue","profit"], markers=True, title="Monthly revenue and profit"), use_container_width=True)
cat = filtered.groupby("category", as_index=False)[["revenue","profit"]].sum().sort_values("revenue", ascending=False)
right.plotly_chart(px.bar(cat, x="category", y="revenue", color="category", title="Revenue by category"), use_container_width=True)
region = filtered.groupby("region", as_index=False)[["revenue","profit"]].sum()
st.plotly_chart(px.bar(region, x="region", y=["revenue","profit"], barmode="group", title="Regional performance"), use_container_width=True)
st.subheader("Top products")
top = filtered.groupby("product", as_index=False).agg(revenue=("revenue","sum"), units=("units","sum"), profit=("profit","sum")).sort_values("revenue", ascending=False).head(10)
st.dataframe(top, use_container_width=True, hide_index=True)
st.download_button("Download filtered data", filtered.to_csv(index=False), "filtered_sales.csv", "text/csv")
