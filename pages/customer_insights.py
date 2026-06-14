import streamlit as st
import pandas as pd
df = pd.read_csv("data/customers.csv")

total_customers = len(df)

st.metric(
    "Total Interactions",
    total_customers
)

import plotly.express as px

outcomes = (
    df["Outcome"]
    .value_counts()
    .reset_index()
)

fig = px.pie(
    outcomes,
    names="Outcome",
    values="count",
    title="Customer Outcome Distribution"
)

st.plotly_chart(fig)

closed_sales = len(
    df[df["Outcome"] == "Sale Closed"]
)

conversion_rate = (
    closed_sales / len(df)
) * 100

st.metric(
    "Conversion Rate",
    f"{conversion_rate:.1f}%"
)

top_product = (
    df["Product"]
    .value_counts()
    .idxmax()
)

st.metric(
    "Most Discussed Product",
    top_product
)

followups = df[
    df["Outcome"] == "Follow-up Needed"
]

st.dataframe(followups)

fig = px.bar(
    df.groupby("Location")
      .size()
      .reset_index(name="Customers"),
    x="Location",
    y="Customers"
)

st.plotly_chart(fig)