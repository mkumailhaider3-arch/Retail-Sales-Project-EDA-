"""Ten required visualizations built with Matplotlib and Seaborn."""
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import streamlit as st

sns.set_theme(style="whitegrid", palette="deep")


def _show(fig):
    fig.tight_layout()
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)


def render_all_charts(df: pd.DataFrame):
    st.subheader("Sales & product overview")
    c1, c2 = st.columns(2)
    with c1:
        fig, ax = plt.subplots(figsize=(7, 4))
        category_sales = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)
        ax.pie(category_sales, labels=category_sales.index, autopct="%1.1f%%", startangle=90)
        ax.set_title("1. Sales Share by Category")
        _show(fig)
    with c2:
        fig, ax = plt.subplots(figsize=(7, 4))
        sns.histplot(df["Sales"], bins=30, kde=True, ax=ax)
        ax.set(title="2. Distribution of Order-Line Sales", xlabel="Sales ($)", ylabel="Frequency")
        _show(fig)

    c1, c2 = st.columns(2)
    with c1:
        monthly = df.set_index("Order Date").resample("MS")["Sales"].sum()
        fig, ax = plt.subplots(figsize=(7, 4))
        ax.plot(monthly.index, monthly.values, marker="o", linewidth=2)
        ax.set(title="3. Monthly Sales Trend", xlabel="Order month", ylabel="Sales ($)")
        ax.tick_params(axis="x", rotation=35)
        _show(fig)
    with c2:
        by_cat = df.groupby("Sub-Category" if "Sub-Category" in df else "Category")["Sales"].sum().sort_values()
        fig, ax = plt.subplots(figsize=(7, 5))
        by_cat.plot(kind="barh", ax=ax)
        ax.set(title="4. Sales by Product Sub-Category", xlabel="Sales ($)", ylabel="Sub-category")
        _show(fig)

    st.subheader("Relationships & profitability")
    c1, c2 = st.columns(2)
    with c1:
        fig, ax = plt.subplots(figsize=(7, 4))
        sample = df.sample(min(2500, len(df)), random_state=42)
        sns.scatterplot(data=sample, x="Sales", y="Profit", hue="Category" if "Category" in sample else None, alpha=.65, ax=ax)
        ax.set(title="5. Sales vs Profit", xlabel="Sales ($)", ylabel="Profit ($)")
        _show(fig)
    with c2:
        group_col = "Category" if "Category" in df else "Segment"
        fig, ax = plt.subplots(figsize=(7, 4))
        sns.boxplot(data=df, x=group_col, y="Profit", ax=ax)
        ax.set(title="6. Profit Spread by Category", xlabel=group_col, ylabel="Profit ($)")
        ax.tick_params(axis="x", rotation=15)
        _show(fig)

    numeric = df.select_dtypes(include="number").select_dtypes(exclude="bool")
    if not numeric.empty:
        fig, ax = plt.subplots(figsize=(8, 5))
        sns.heatmap(numeric.corr(numeric_only=True), cmap="vlag", center=0, annot=True, fmt=".2f", ax=ax)
        ax.set_title("7. Numerical Feature Correlation Heatmap")
        _show(fig)

    monthly_area = df.set_index("Order Date").resample("MS")["Sales"].sum()
    fig, ax = plt.subplots(figsize=(9, 4))
    ax.fill_between(monthly_area.index, monthly_area.values, alpha=.35)
    ax.plot(monthly_area.index, monthly_area.values, linewidth=1.5)
    ax.set(title="8. Monthly Sales Area Chart", xlabel="Order month", ylabel="Sales ($)")
    ax.tick_params(axis="x", rotation=35)
    _show(fig)

    c1, c2 = st.columns(2)
    with c1:
        fig, ax = plt.subplots(figsize=(7, 4))
        count_col = "Sub-Category" if "Sub-Category" in df else "Category"
        order = df[count_col].value_counts().index
        sns.countplot(data=df, y=count_col, order=order, ax=ax)
        ax.set(title="9. Order-Line Count by Sub-Category", xlabel="Number of records", ylabel=count_col)
        _show(fig)
    with c2:
        fig, ax = plt.subplots(figsize=(7, 4))
        violin_col = "Category" if "Category" in df else "Segment"
        # Sampling keeps the violin plot responsive on larger data files.
        violin_data = df.sample(min(5000, len(df)), random_state=7)
        sns.violinplot(data=violin_data, x=violin_col, y="Sales", cut=0, ax=ax)
        ax.set(title="10. Sales Distribution by Category", xlabel=violin_col, ylabel="Sales ($)")
        ax.tick_params(axis="x", rotation=15)
        _show(fig)
