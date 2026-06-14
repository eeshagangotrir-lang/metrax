import streamlit as st
sales = st.number_input(
    "Number of Sales",
    min_value=0
)

customers = st.number_input(
    "Number of Customers",
    min_value=0
)

import pandas as pd

df = pd.read_csv("data/sales.csv")

sales = df["Sales"].sum()
customers = df["Customers"].sum()

score = sales * 5 + customers * 2

score= (
sales*5
+
customers*2
)

progress=min(score/500,1.0)

st.progress(progress)

if score>=500:
    st.success("Gold Bonus")
elif score>=300:
    st.info("Silver Bonus")
else:
    st.warning("Bronze Bonus")

if score >= 500:
    st.balloons()
    st.success("🏆 Gold Bonus Achieved!")

elif score >= 300:
    st.info("🥈 Silver Bonus Achieved!")

else:
    st.warning("🥉 Bronze Level")

if score >= 800:
    st.success("👑 Revenue King")

elif score >= 600:
    st.success("🏆 Sales Champion")

elif score >= 400:
    st.success("⭐ Top Closer")

elif score >= 200:
    st.success("🚀 Rising Star")