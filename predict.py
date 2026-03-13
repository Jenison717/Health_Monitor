import joblib
import pandas as pd

model = joblib.load("model/bp_model.pkl")

def risk_description(percent):

    if percent < 30:
        return "Low likelihood of hypertension. Maintain healthy lifestyle."

    elif percent < 60:
        return "Moderate risk detected. Lifestyle improvement recommended."

    else:
        return "High hypertension risk. Medical consultation advised."



def predict_risk(bmi, smoker, alcohol,
                 physical, fruits, veggies,
                 age, sex):

    data = pd.DataFrame([[
        bmi, smoker, alcohol,
        physical, fruits,
        veggies, age, sex
    ]],
    columns=[
        'BMI','Smoker','HvyAlcoholConsump',
        'PhysActivity','Fruits','Veggies',
        'Age','Sex'
    ])

    result = model.predict(data)

    probability = model.predict_proba(data)

    percent = round(probability[0][1] * 100, 2)

    if result[0] == 1:
        return "HIGH RISK", percent
    else:
        return "LOW RISK", percent