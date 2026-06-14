import streamlit as st
import pandas as pd

st.title("📈 Promotion Tracker")

# Read sales data
try:
    df = pd.read_csv("data/sales.csv")

    total_sales = df["Sales"].sum()

except:
    total_sales = 0

# User role
role = st.selectbox(
    "Select Your Current Role",
    [
        "Sales Trainee",
        "Sales Representative",
        "Senior Sales Representative",
        "Team Leader",
        "Area Sales Manager",
        "Regional Sales Manager"
    ]
)

promotion_targets = {
    "Sales Trainee": 20,
    "Sales Representative": 50,
    "Senior Sales Representative": 80,
    "Team Leader": 400,
    "Area Sales Manager": 1000,
    "Regional Sales Manager": 2000
}

target = promotion_targets[role]

progress = (total_sales / target) * 100

st.metric(
    "Promotion Progress",
    f"{progress:.1f}%"
)

st.progress(min(progress / 100, 1.0))

if total_sales >= target:
    st.balloons()
    st.success("🎉 Eligible For Promotion")

else:
    remaining = target - total_sales

    st.warning(
        f"{remaining} more sales needed for promotion."
    )

st.write(f"Current Sales: {total_sales}")
st.write(f"Target Sales: {target}")

user_df = pd.read_csv("data/users.csv")

role = user_df.iloc[0]["Role"]

target = promotion_targets[role]