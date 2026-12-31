from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.express as px
from download_dataset import ensure_dataset
from filters import apply_filters
from charts import build_charts

st.set_page_config(page_title="Retail Sales Analytics Dashboard", page_icon="🛍️", layout="wide")
st.title("🛍️ Retail Sales Analytics Dashboard")
st.caption("Explore sales, profitability, customer segments and product performance.")

@st.cache_data
def load_data():
    path = ensure_dataset()
    df = pd.read_csv(path, encoding="latin-1")
    for col in ["Order Date", "Ship Date"]:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors="coerce")
    return df

try:
    df = load_data()
except Exception as e:
    st.error("Dataset could not be downloaded or loaded.")
    st.code(str(e))
    st.info("Check the app logs and confirm that the Streamlit server has internet access.")
    st.stop()

with st.sidebar:
    st.header("Filters")
    filtered = apply_filters(df)

st.success(f"Dataset loaded: {len(df):,} rows")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Sales", f"${filtered['Sales'].sum():,.0f}")
c2.metric("Total Profit", f"${filtered['Profit'].sum():,.0f}")
c3.metric("Orders", f"{filtered['Order ID'].nunique():,}" if "Order ID" in filtered else f"{len(filtered):,}")
c4.metric("Customers", f"{filtered['Customer ID'].nunique():,}" if "Customer ID" in filtered else "N/A")

if filtered.empty:
    st.warning("No rows match the selected filters. Change filters in the sidebar.")
    st.stop()

build_charts(filtered)

with st.expander("View filtered data"):
    st.dataframe(filtered, use_container_width=True)
    st.download_button("Download filtered CSV", filtered.to_csv(index=False).encode("utf-8"), "filtered_retail_sales.csv", "text/csv")
