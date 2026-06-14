import streamlit as st
import pandas as pd
from datetime import date

st.title("Sales Entry")

today=date.today()

sales=st.number_input(
    "Number of Sales",
    min_value=0
)

customers=st.number_input(
    "Number of Customers Visited",
    min_value=0
)

notes=st.text_area(
    "Customer Interaction Notes"
)

if st.button("Submit"):

    row={
        "Date":today,
        "Sales":sales,
        "Customers":customers,
        "Notes":notes
    }

    df=pd.DataFrame([row])

    df.to_csv(
        "data/sales.csv",
        mode="a",
        header=False,
        index=False
    )

    st.success("Data Recorded")

if st.button("Submit"):

    # save data

    st.success("Sales Data Recorded Successfully")

    if sales >= 10:
        st.balloons()
        st.success("🔥 Great Job! 10+ sales recorded today!")