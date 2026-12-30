import streamlit as st

st.set_page_config(page_title="BMI Calculator")
st.title("BMI Calculator")

with st.sidebar:
    st.header("Settings")
    unit = st.selectbox("Weight unit", ["kg", "lb"])

with st.form("bmi_form"):
    col1, col2 = st.columns(2)
    with col1:
        weight = st.number_input(f"Weight ({unit})", min_value=1.0, max_value=700.0, value=60.0)
    with col2:
        height = st.slider("Height (cm)", 100, 220, 165)
        age = st.number_input("Age", min_value=2, max_value=120, value=20)
    submitted = st.form_submit_button("Calculate")

if submitted:
    weight_kg = weight * 0.45359237 if unit == "lb" else weight
    bmi = weight_kg / (height / 100) ** 2
    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Healthy range"
    elif bmi < 30:
        category = "Overweight"
    else:
        category = "Obese range"
    st.metric("Your BMI", f"{bmi:.1f}")
    if age < 18:
        st.warning("Adult BMI categories do not apply under 18.")
    else:
        st.write(category)

with st.expander("How is BMI calculated?"):
    st.write("BMI is weight in kilograms divided by height in metres squared.")
    st.write("It is a rough screening number and ignores muscle, age and body shape.")