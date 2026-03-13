import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import joblib


data = pd.read_csv("heart_disease_health_indicators_BRFSS2015.csv")


X = data[['BMI',
          'Smoker',
          'HvyAlcoholConsump',
          'PhysActivity',
          'Fruits',
          'Veggies',
          'Age',
          'Sex']]


y = data['HighBP']


X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)


model = LogisticRegression(max_iter=2000)
model.fit(X_train, y_train)


predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)

print("Model Accuracy:", round(accuracy*100,2), "%")


joblib.dump(model, "model/bp_model.pkl")

print("Model trained successfully!")