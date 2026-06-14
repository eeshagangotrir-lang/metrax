import streamlit as st
import pandas as pd

st.title("📄 Reports")

try:
    df = pd.read_csv("data/sales.csv")

    st.subheader("Sales Data")

    st.dataframe(df)

    csv = df.to_csv(index=False)

    st.download_button(
        label="⬇ Download Sales Report",
        data=csv,
        file_name="sales_report.csv",
        mime="text/csv"
    )

except:
    st.warning("No sales data available.")