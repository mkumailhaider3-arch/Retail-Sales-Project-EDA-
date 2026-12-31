import streamlit as st
import plotly.express as px

def build_charts(df):
    left, right = st.columns(2)
    with left:
        if "Order Date" in df and df["Order Date"].notna().any():
            monthly = df.dropna(subset=["Order Date"]).set_index("Order Date").resample("MS").agg(Sales=("Sales", "sum")).reset_index()
            st.subheader("Sales over time")
            st.plotly_chart(px.line(monthly, x="Order Date", y="Sales", markers=True), use_container_width=True)
    with right:
        if "Category" in df:
            summary = df.groupby("Category", as_index=False).agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"))
            st.subheader("Sales by category")
            st.plotly_chart(px.bar(summary, x="Category", y="Sales", color="Category"), use_container_width=True)
    left, right = st.columns(2)
    with left:
        if "Region" in df:
            region = df.groupby("Region", as_index=False).agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"))
            st.subheader("Regional performance")
            st.plotly_chart(px.bar(region, x="Region", y=["Sales", "Profit"], barmode="group"), use_container_width=True)
    with right:
        if "Sub-Category" in df:
            sub = df.groupby("Sub-Category", as_index=False)["Profit"].sum().sort_values("Profit")
            st.subheader("Profit by sub-category")
            st.plotly_chart(px.bar(sub, x="Profit", y="Sub-Category", orientation="h"), use_container_width=True)
    if "Segment" in df:
        st.subheader("Customer segment contribution")
        seg = df.groupby("Segment", as_index=False)["Sales"].sum()
        st.plotly_chart(px.pie(seg, names="Segment", values="Sales", hole=.4), use_container_width=True)
