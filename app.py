import streamlit as st
import joblib
import pandas as pd

# Load trained model
model = joblib.load("student_model.pkl")

# Page configuration
st.set_page_config(
    page_title="Student Performance Predictor",
    page_icon="🎓",
    layout="centered"
)

# Application title
st.title("🎓 Student Performance Predictor")
st.write("Predict whether a student is likely to Pass or Fail.")

st.divider()

# Student input fields
st.subheader("Enter Student Details")

study_hours = st.slider(
    "Daily Study Hours",
    min_value=0.0,
    max_value=10.0,
    value=5.0
)

attendance = st.slider(
    "Attendance (%)",
    min_value=0,
    max_value=100,
    value=75
)

previous_marks = st.slider(
    "Previous Marks",
    min_value=0,
    max_value=100,
    value=60
)

# Prediction button
if st.button("Predict Result"):

    input_data = pd.DataFrame({
        "study_hours": [study_hours],
        "attendance": [attendance],
        "previous_marks": [previous_marks]
    })

    prediction = model.predict(input_data)

    st.subheader("Prediction")

    if prediction[0] == "Pass":
        st.success("The student is likely to PASS! 🎉")
    else:
        st.error("The student is likely to FAIL.")