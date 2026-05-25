import streamlit as st
import pickle
import pandas as pd

# Load the brain
model = pickle.load(open('model.pkl', 'rb'))

st.title("🎓 Student Score Predictor")
st.write("Enter study details to predict the total score.")

# User Inputs
hours = st.slider("Weekly Study Hours", 0, 50, 20)
attendance = st.slider("Attendance %", 0, 100, 75)

if st.button("Predict Score"):
    # Create input matching your model's columns
    input_data = pd.DataFrame([[hours, attendance, 5, False, False, False, False]], 
                              columns=['weekly_self_study_hours', 'attendance_percentage', 'class_participation', 'grade_B', 'grade_C', 'grade_D', 'grade_F'])
    prediction = model.predict(input_data)
    final_score = min(prediction[0], 100.0)
    st.success(f"Estimated Total Score: {final_score:.2f}")

    # 1. Grade Classifier
    grade = "A" if final_score >= 90 else "B" if final_score >= 80 else "C" if final_score >= 70 else "D" if final_score >= 60 else "F"
    st.metric(label="Predicted Grade", value=grade)

    # 2. Smart Advice
    if final_score < 90:
        st.info(f"💡 Tip: Try increasing study hours to reach an 'A'!")
    else:
        st.balloons() # Fun celebration for top scores

    # 3. Quick Comparison Chart
    st.bar_chart(pd.DataFrame({"Hours": [hours, 22.5]}, index=["You", "Average Student"]))