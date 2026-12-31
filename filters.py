"""Reusable, dataset-aware dashboard filtering functions."""
import pandas as pd
import streamlit as st


def render_filters(df: pd.DataFrame) -> dict:
    values = {}
    date_col = "Order Date" if "Order Date" in df else None
    if date_col:
        min_date, max_date = df[date_col].min().date(), df[date_col].max().date()
        values["date_range"] = st.date_input("Order date range", value=(min_date, max_date), min_value=min_date, max_value=max_date, key="filter_date")
    if "Category" in df:
        opts = sorted(df["Category"].dropna().astype(str).unique())
        values["category"] = st.multiselect("Category", opts, default=opts, key="filter_category")
    numeric_col = "Sales" if "Sales" in df else None
    if numeric_col:
        lo, hi = float(df[numeric_col].min()), float(df[numeric_col].max())
        values["numeric_range"] = st.slider("Sales range", min_value=lo, max_value=hi, value=(lo, hi), key="filter_sales")
    if "Region" in df:
        opts = sorted(df["Region"].dropna().astype(str).unique())
        values["region"] = st.multiselect("Region (multi-select)", opts, default=opts, key="filter_region")
    elif "Segment" in df:
        opts = sorted(df["Segment"].dropna().astype(str).unique())
        values["region"] = st.multiselect("Segment (multi-select)", opts, default=opts, key="filter_region")
    values["search"] = st.text_input("Search keyword (product / customer / city)", key="filter_search")
    return values


def apply_filters(df: pd.DataFrame, values: dict) -> pd.DataFrame:
    out = df.copy()
    date_range = values.get("date_range")
    if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
        start, end = pd.Timestamp(date_range[0]), pd.Timestamp(date_range[1]) + pd.Timedelta(days=1) - pd.Timedelta(microseconds=1)
        out = out[out["Order Date"].between(start, end)]
    if "category" in values and "Category" in out:
        out = out[out["Category"].astype(str).isin(values["category"])]
    if "numeric_range" in values and "Sales" in out:
        low, high = values["numeric_range"]
        out = out[out["Sales"].between(low, high)]
    if "region" in values:
        col = "Region" if "Region" in out else ("Segment" if "Segment" in out else None)
        if col:
            out = out[out[col].astype(str).isin(values["region"])]
    term = str(values.get("search", "")).strip().lower()
    if term:
        text_cols = out.select_dtypes(include=["object", "string"]).columns
        mask = pd.Series(False, index=out.index)
        for col in text_cols:
            mask |= out[col].astype(str).str.lower().str.contains(term, na=False, regex=False)
        out = out[mask]
    return out
