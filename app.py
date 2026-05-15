import streamlit as st
import numpy as np
import joblib
from tensorflow.keras.models import load_model

# Load trained model and scaler
model = load_model("model/ann_model.keras", compile=False)
scaler = joblib.load("model/scaler.pkl")

# App Title
st.title("Student Performance Prediction App")

st.write("Enter student details to predict performance.")

# Input Fields
student_id = st.number_input("Student ID", min_value=0)

age = st.number_input("Age", min_value=1)

gender = st.selectbox(
    "Gender",
    ["Male", "Female"]
)

course = st.selectbox(
    "Course",
    ["BTech", "BSc", "BCom", "MBA"]
)

study_hours = st.number_input(
    "Study Hours",
    min_value=0.0
)

class_attendance = st.number_input(
    "Class Attendance (%)",
    min_value=0.0,
    max_value=100.0
)

internet_access = st.selectbox(
    "Internet Access",
    ["Yes", "No"]
)

sleep_hours = st.number_input(
    "Sleep Hours",
    min_value=0.0
)

sleep_quality = st.selectbox(
    "Sleep Quality",
    ["Poor", "Average", "Good"]
)

study_method = st.selectbox(
    "Study Method",
    ["Self Study", "Group Study", "Online"]
)

facility_rating = st.number_input(
    "Facility Rating",
    min_value=0.0,
    max_value=10.0
)

exam_difficulty = st.selectbox(
    "Exam Difficulty",
    ["Easy", "Medium", "Hard"]
)

# Prediction Button
if st.button("Predict Performance"):

    # Encoding categorical variables
    gender = 1 if gender == "Male" else 0

    internet_access = 1 if internet_access == "Yes" else 0

    sleep_quality_map = {
        "Poor": 0,
        "Average": 1,
        "Good": 2
    }

    sleep_quality = sleep_quality_map[sleep_quality]

    study_method_map = {
        "Self Study": 0,
        "Group Study": 1,
        "Online": 2
    }

    study_method = study_method_map[study_method]

    course_map = {
        "BTech": 0,
        "BSc": 1,
        "BCom": 2,
        "MBA": 3
    }

    course = course_map[course]

    difficulty_map = {
        "Easy": 0,
        "Medium": 1,
        "Hard": 2
    }

    exam_difficulty = difficulty_map[exam_difficulty]

    # Create input array
    input_data = np.array([[
        student_id,
        age,
        gender,
        course,
        study_hours,
        class_attendance,
        internet_access,
        sleep_hours,
        sleep_quality,
        study_method,
        facility_rating,
        exam_difficulty
    ]])

    # Scale input data
    input_scaled = scaler.transform(input_data)

    # Make prediction
    prediction = model.predict(input_scaled)

    # Show result
    st.success(
        f"Predicted Performance Score: {prediction[0][0]:.2f}"
    )