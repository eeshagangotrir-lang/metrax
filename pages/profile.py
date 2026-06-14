import streamlit as st

st.title("Employee Profile")

name=st.text_input("Full Name")

age=st.number_input(
    "Age",
    min_value=18,
    max_value=65
)

doj=st.date_input(
    "Date of Joining"
)

email=st.text_input(
    "Work Email"
)

gender=st.selectbox(
    "Gender",
    ["Male","Female","Other"]
)

role=st.selectbox(
    "Role",
    [
        "Sales Trainee",
        "Sales Representative",
        "Senior Sales Representative",
        "Team Leader",
        "Area Sales Manager",
        "Regional Sales Manager",
        "Sales Director"
    ]
)

if st.button("Save Profile"):
    st.success("Profile Created Successfully")