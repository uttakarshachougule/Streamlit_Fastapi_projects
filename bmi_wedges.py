import streamlit as st
st.title("BMI Calculator")
weight = st.number_input("Weight (kg)", min_value=1.0, max_value=300.0, value=60.0)
height = st.slider("Height (cm)", 100, 220, 165)
if st.button("Calculate"):
 bmi = weight / (height / 100) ** 2
 st.metric("Your BMI", f"{bmi:.1f}")