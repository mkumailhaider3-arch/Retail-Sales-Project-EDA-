"""Retail Sales Analytics Dashboard - Streamlit entry point."""
from pathlib import Path
import streamlit as st
import pandas as pd
from filters import apply_filters, render_filters
from charts import render_all_charts

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "Sample - Superstore.csv"

st.set_page_config(page_title="Retail Sales Dashboard", page_icon="🛍️", layout="wide")

@st.cache_data(show_spinner="Loading and preparing retail data...")
def load_data(path: str) -> pd.DataFrame:
    df = pd.read_csv(path, encoding="latin1")
    df.columns = [str(c).strip() for c in df.columns]
    # Support common variants found in mirrors of Tableau's sample dataset.
    rename = {"Country/Region": "Country", "Order Date": "Order Date", "Sub-Category": "Sub-Category"}
    df = df.rename(columns=rename)
    required = {"Order Date", "Sales", "Profit", "Quantity", "Category"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Dataset is missing required columns: {', '.join(sorted(missing))}")
    df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")
    if "Ship Date" in df.columns:
        df["Ship Date"] = pd.to_datetime(df["Ship Date"], errors="coerce")
    for col in ["Sales", "Profit", "Quantity", "Discount"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.drop_duplicates().copy()
    df = df.dropna(subset=["Order Date", "Sales", "Profit", "Category"])
    df["Order Month"] = df["Order Date"].dt.to_period("M").dt.to_timestamp()
    df["Order Year"] = df["Order Date"].dt.year
    return df

st.markdown("<style>.block-container{padding-top:1.5rem}.kpi{background:#12263A;padding:16px 18px;border-radius:12px;color:white;border:1px solid #24445f}.kpi-label{font-size:13px;color:#b8c9d8}.kpi-value{font-size:25px;font-weight:700;margin-top:5px}</style>", unsafe_allow_html=True)
st.title("🛍️ Retail Sales Analytics Dashboard")
st.caption("Explore sales, profitability, customer segments and product performance across time and regions.")

if not DATA_PATH.exists():
    st.warning("Dataset file abhi data/ folder mein nahi mila. Pehle README.md ke 'Dataset setup' section se CSV download karke data/ folder mein rakhein.")
    st.markdown("**Expected file:** `data/Sample - Superstore.csv`")
    st.link_button("Open dataset download page", "https://github.com/DataScienceRoadMapDSRM/Tableau-Dashboards-info/blob/main/Sample%20-%20Superstore.csv")
    st.stop()

try:
    raw = load_data(str(DATA_PATH))
except Exception as exc:
    st.error(f"Dataset load nahi ho saka: {exc}")
    st.stop()

with st.sidebar:
    st.header("🔎 Dashboard Filters")
    filter_values = render_filters(raw)
    if st.button("↺ Reset all filters", use_container_width=True):
        for key in list(st.session_state.keys()):
            if key.startswith("filter_"):
                del st.session_state[key]
        st.rerun()

filtered = apply_filters(raw, filter_values)
if filtered.empty:
    st.info("In filters ke saath koi record nahi mila. Filters reset ya broaden karein.")
    st.stop()

sales = filtered["Sales"].sum()
profit = filtered["Profit"].sum()
orders = filtered["Order ID"].nunique() if "Order ID" in filtered else len(filtered)
quantity = filtered["Quantity"].sum()
profit_margin = (profit / sales * 100) if sales else 0
kpis = [("Total Sales", f"${sales:,.0f}"), ("Total Profit", f"${profit:,.0f}"), ("Orders", f"{orders:,.0f}"), ("Units Sold", f"{quantity:,.0f}"), ("Profit Margin", f"{profit_margin:.1f}%")]
cols = st.columns(len(kpis))
for col, (label, value) in zip(cols, kpis):
    with col:
        st.markdown(f'<div class="kpi"><div class="kpi-label">{label}</div><div class="kpi-value">{value}</div></div>', unsafe_allow_html=True)

st.caption(f"Showing {len(filtered):,} of {len(raw):,} cleaned records")
render_all_charts(filtered)

with st.expander("About this dashboard & data quality"):
    st.write("Dataset: Tableau Sample Superstore (fictional training transactions). The dashboard drops duplicate rows, parses date fields, converts numeric measures and removes rows missing core analysis fields. The original downloaded CSV is preserved.")
    st.write(f"Rows after cleaning: {len(raw):,} | Columns available: {len(raw.columns)} | Date range: {raw['Order Date'].min().date()} to {raw['Order Date'].max().date()}")
