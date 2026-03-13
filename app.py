import time
import streamlit as st
from predict import predict_risk, risk_description
from recommendation import lifestyle_advice
from database import save_patient
from report_generator import create_report

st.title("AI Hypertension Monitoring System")


def age_to_group(age: int):
    """Map chronological age to BRFSS age group codes used by the model."""
    age_groups = [
        (24, 1, "18-24"),
        (29, 2, "25-29"),
        (34, 3, "30-34"),
        (39, 4, "35-39"),
        (44, 5, "40-44"),
        (49, 6, "45-49"),
        (54, 7, "50-54"),
        (59, 8, "55-59"),
        (64, 9, "60-64"),
        (69, 10, "65-69"),
        (74, 11, "70-74"),
        (79, 12, "75-79"),
    ]

    for upper, code, label in age_groups:
        if age <= upper:
            return code, label

    return 13, "80+"


name = st.text_input("Patient Name")

col1, col2 = st.columns(2)
with col1:
    weight = st.number_input(
        "Weight (kg)", min_value=20.0, max_value=250.0, value=70.0, step=0.5
    )
with col2:
    height_cm = st.number_input(
        "Height (cm)", min_value=120.0, max_value=220.0, value=170.0, step=0.5
    )

bmi = weight / ((height_cm / 100) ** 2) if height_cm else 0
st.metric("Calculated BMI", f"{bmi:.1f}")

age_years = int(st.number_input("Age (years)", min_value=18, max_value=100, value=35))
age_group, age_label = age_to_group(age_years)
st.caption(f"Mapped to model age group: {age_label} (code {age_group})")

smoking = 1 if st.radio("Smoking", ["No", "Yes"], horizontal=True) == "Yes" else 0
alcohol = 1 if st.radio("Alcohol Drinking", ["No", "Yes"], horizontal=True) == "Yes" else 0
physical = 1 if st.radio("Physical Activity", ["No", "Yes"], horizontal=True) == "Yes" else 0
fruits = 1 if st.radio("Consumes Fruits", ["No", "Yes"], horizontal=True) == "Yes" else 0
veggies = 1 if st.radio("Consumes Veggies", ["No", "Yes"], horizontal=True) == "Yes" else 0
gender_choice = st.radio("Gender", ["Female", "Male", "Other"], horizontal=True)
sex = 1 if gender_choice == "Male" else 0  # Model expects 0/1; map Other to 0
if gender_choice == "Other":
    st.caption("Model uses the closest available category for 'Other'.")

if st.button("Analyze Health"):
    if not name:
        st.warning("Please enter the patient's name.")
    elif bmi <= 0:
        st.error("Please enter valid height and weight to calculate BMI.")
    else:
        risk, percent = predict_risk(
            bmi, smoking, alcohol,
            physical, fruits, veggies,
            age_group, sex
        )

        description = risk_description(percent)

        advice = lifestyle_advice(
            smoking, alcohol,
            physical, fruits, veggies,
            bmi, age_years
        )

        score = int(round(100 - percent))

        st.success(f"Risk Level: {risk}")

        st.markdown(
            f"<div style='background:#ffe8e6;padding:12px;border-radius:8px;"
            f"border:2px solid #e63946;text-align:center;'>"
            f"<span style='font-size:22px;font-weight:700;color:#e63946;'>Risk Probability: {percent}%</span>"
            f"</div>",
            unsafe_allow_html=True,
        )

        st.metric("Calculated BMI", f"{bmi:.1f}")
        st.write(f"Age: {int(age_years)} years (group {age_label})")

        st.info(description)

        st.subheader("Risk Reduction Plan")

        for tip in advice:
            st.write("•", tip)

        risk_bar = st.progress(0)
        target_risk = min(int(percent), 100)
        for i in range(0, target_risk + 1, 5):
            risk_bar.progress(i / 100)
            time.sleep(0.01)

        st.write(f"Health Score: {score}/100")
        score_bar = st.progress(0)
        for i in range(0, score + 1, 5):
            score_bar.progress(i / 100)
            time.sleep(0.01)

        if percent > 60:
            st.warning("Consult a doctor within 1 month.")
        elif percent > 30:
            st.info("Schedule a blood pressure check every 3 months.")
        else:
            st.success("Maintain healthy lifestyle and re-check annually.")

        # Save to database
        save_patient(name, age_years, bmi, risk, score)

        # Generate PDF report
        create_report(name, age_years, age_label, bmi, risk, percent, score, advice)

        st.success("Patient data saved successfully.")
        st.success("Medical report generated.")

        # Download button
        with open(f"{name}_report.pdf", "rb") as file:
            st.download_button(
                label="Download Medical Report",
                data=file,
                file_name=f"{name}_report.pdf",
                mime="application/pdf"
            )
