def lifestyle_advice(smoking, alcohol,
                     physical, fruits, veggies,
                     bmi, age):
    """Generate actionable lifestyle advice tailored to key risk factors."""

    advice = []

    if bmi < 18.5:
        advice.append("Increase calorie-dense, nutritious foods to reach a healthy BMI.")
    elif bmi < 25:
        advice.append("Maintain current weight; pair balanced meals with regular movement.")
    elif bmi < 30:
        advice.append("Aim to lose 5–7% of body weight through portion control and activity.")
    else:
        advice.append("Work toward 10% weight loss over 6 months with dietitian-guided plan.")

    if smoking == 1:
        advice.append("Start a quit plan; consider nicotine replacement and support groups.")

    if alcohol == 1:
        advice.append("Keep alcohol to ≤1 drink/day (women) or ≤2 (men); add 2 dry days weekly.")

    if physical == 0:
        advice.append("Target 150 minutes/week of brisk walking or cycling plus 2 strength sessions.")

    if fruits == 0 or veggies == 0:
        advice.append("Eat at least 5 servings of fruits/veggies daily; fill half your plate with plants.")

    if age >= 60:
        advice.append("Limit sodium to ~1500 mg/day and check blood pressure at home weekly.")
    elif age >= 40:
        advice.append("Keep sodium under 2000 mg/day; track readings in a simple BP log.")

    if not advice:
        advice.append("Lifestyle looks healthy—keep it up and monitor BP periodically.")

    return advice
