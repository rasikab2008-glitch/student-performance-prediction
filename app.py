import streamlit as st
import pandas as pd
import pickle

# Load trained model
with open("student_model.pkl", "rb") as file:
    model = pickle.load(file)

st.title("Student Performance Prediction")
st.write("Predict a student's expected final score")

# Student details
study_hours = st.number_input("Study Hours", 0, 24, 4)
attendance = st.number_input("Attendance (%)", 0, 100, 80)
previous_marks = st.number_input("Previous Marks", 0, 100, 70)
assignment = st.number_input("Assignment Completion (%)", 0, 100, 80)

# Prediction button
if st.button("Predict Performance"):

    new_student = pd.DataFrame({
        "study_hours": [study_hours],
        "attendance": [attendance],
        "previous_marks": [previous_marks],
        "assignment_completion": [assignment]
    })

    prediction = model.predict(new_student)

    st.success(f"Predicted Final Score: {prediction[0]:.2f}")
