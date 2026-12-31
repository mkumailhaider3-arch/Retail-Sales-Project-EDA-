import streamlit as st

def apply_filters(df):
    data = df.copy()
    if "Region" in data:
        regions = st.multiselect("Region", sorted(data["Region"].dropna().unique()), default=sorted(data["Region"].dropna().unique()))
        if regions: data = data[data["Region"].isin(regions)]
    if "Category" in data:
        categories = st.multiselect("Category", sorted(data["Category"].dropna().unique()), default=sorted(data["Category"].dropna().unique()))
        if categories: data = data[data["Category"].isin(categories)]
    if "Segment" in data:
        segments = st.multiselect("Customer Segment", sorted(data["Segment"].dropna().unique()), default=sorted(data["Segment"].dropna().unique()))
        if segments: data = data[data["Segment"].isin(segments)]
    if "Order Date" in data and data["Order Date"].notna().any():
        min_date, max_date = data["Order Date"].min().date(), data["Order Date"].max().date()
        selected = st.date_input("Order date range", value=(min_date, max_date), min_value=min_date, max_value=max_date)
        if isinstance(selected, tuple) and len(selected) == 2:
            data = data[data["Order Date"].dt.date.between(selected[0], selected[1])]
    return data
