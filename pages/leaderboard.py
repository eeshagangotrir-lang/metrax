import streamlit as st
import pandas as pd

st.title("🏆 Leaderboard")

df = pd.read_csv("data/sales.csv")

leaderboard = (
    df.groupby("Employee")["Sales"]
    .sum()
    .reset_index()
    .sort_values(
        "Sales",
        ascending=False
    )
)

st.dataframe(leaderboard)