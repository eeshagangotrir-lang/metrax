import streamlit as st
import pandas as pd

st.title("🤖 AI Sales Insights")

df = pd.read_csv("data/sales.csv")

latest_sales = df["Sales"].iloc[-1]
avg_sales = df["Sales"].mean()

if latest_sales > avg_sales:
    st.success(
        "Sales performance is above average."
    )

elif latest_sales < avg_sales:
    st.warning(
        "Sales performance is below average."
    )

else:
    st.info(
        "Sales performance is stable."
    )