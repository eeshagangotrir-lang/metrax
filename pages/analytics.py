import streamlit as st
import pandas as pd
import plotly.express as px

st.title("Performance Analytics")

df=pd.read_csv("data/sales.csv")

fig=px.line(
    df,
    x="Date",
    y="Sales",
    title="Sales Trend"
)

st.plotly_chart(fig,
                use_container_width=True)

total_sales=df["Sales"].sum()

avg_sales=df["Sales"].mean()

best_day=df["Sales"].max()

c1,c2,c3=st.columns(3)

c1.metric("Total Sales",
          total_sales)

c2.metric("Average Sales",
          round(avg_sales,2))

c3.metric("Best Day",
          best_day)

df["Change"]=df["Sales"].pct_change()*100

latest=df["Change"].iloc[-1]

if latest>0:
    st.success(
        f"Sales Increased by {latest:.2f}%"
    )

else:
    st.error(
        f"Sales Decreased by {abs(latest):.2f}%"
    )