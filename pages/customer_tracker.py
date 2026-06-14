import streamlit as st
import pandas as pd
from datetime import date

st.title("👥 Customer Interaction Tracker")

customer = st.text_input("Customer Name")

location = st.text_input("Location")

product = st.text_input("Product Discussed")

outcome = st.selectbox(
    "Outcome",
    [
        "Interested",
        "Not Interested",
        "Follow-up Needed",
        "Sale Closed"
    ]
)

if st.button("Save Interaction"):

    row = {
        "Date": date.today(),
        "Customer": customer,
        "Location": location,
        "Product": product,
        "Outcome": outcome
    }

    df = pd.DataFrame([row])

    df.to_csv(
        "data/customers.csv",
        mode="a",
        header=False,
        index=False
    )

    st.success("Interaction Saved")