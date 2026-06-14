import streamlit as st

st.set_page_config(
    page_title="Metrax",
    page_icon="📈",
    layout="wide"
)

st.title("📈 METRAX")

st.subheader("Measure. Monitor. Maximize")

st.markdown("---")

st.write("""
Welcome to Metrax.

A smart sales performance tracking platform for field sales teams.
""")

col1,col2,col3=st.columns(3)

with col1:
    st.page_link("pages/profile.py",
                 label="👤 Profile")

with col2:
    st.page_link("pages/sales_entry.py",
                 label="💰 Sales Entry")

with col3:
    st.page_link("pages/analytics.py",
                 label="📊 Analytics")

st.page_link(
    "pages/reports.py",
    label="📄 Reports"
)

st.page_link("pages/customer_tracker.py", label="👥 Customer Tracker")
st.page_link("pages/ai_insights.py", label="🤖 AI Insights")
st.page_link("pages/leaderboard.py", label="🏆 Leaderboard")

st.page_link(
    "pages/customer_insights.py",
    label="🔍 Customer Insights"
)