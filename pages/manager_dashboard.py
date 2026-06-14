import streamlit as st
import pandas as pd
import plotly.express as px

st.title("👨‍💼 Manager Dashboard")

try:
    df = pd.read_csv("data/sales.csv")

    # Basic metrics
    total_team_sales = df["Sales"].sum()
    team_average = df["Sales"].mean()
    best_day = df["Sales"].max()

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Team Sales", total_team_sales)
    col2.metric("Average Sales", round(team_average, 2))
    col3.metric("Best Day Sales", best_day)

    # Sales chart
    fig = px.bar(
        df,
        x="Date",
        y="Sales",
        title="Team Sales Performance"
    )

    st.plotly_chart(fig, use_container_width=True)

    # Ranking table
    ranking = (
        df.sort_values(
            "Sales",
            ascending=False
        )
    )

    st.subheader("Sales Ranking")

    st.dataframe(ranking)

except FileNotFoundError:
    st.warning("No sales data found. Please enter sales first.")