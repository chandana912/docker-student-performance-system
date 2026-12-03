import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Student Performance Analysis",
    page_icon="📊",
    layout="wide"
)

st.title("Student Performance Analysis System")
st.write("Dockerized Student Analytics Application")

name = st.text_input("Student Name")
marks = st.number_input(
    "Enter Marks",
    min_value=0,
    max_value=100,
    value=0
)

if st.button("Analyze Performance"):
    if name.strip():
        grade = (
            "A" if marks >= 90 else
            "B" if marks >= 75 else
            "C" if marks >= 60 else
            "D" if marks >= 40 else
            "F"
        )

        st.success(f"Student: {name}")
        st.metric("Marks", marks)
        st.metric("Grade", grade)
    else:
        st.warning("Please enter student name.")
