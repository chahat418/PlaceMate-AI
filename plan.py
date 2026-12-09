
import joblib
import pandas as pd

# Load the trained machine learning model
model = joblib.load("model.pkl")

# Take student information
cgpa = float(input("Enter your CGPA: "))

aptitude = float(input("Enter your Aptitude Score: "))

communication = float(input("Enter your Communication Score: "))

internship = input("Do you have an internship? (Yes/No): ")

# Create student data
student = pd.DataFrame([{
    "cgpa": cgpa,
    "aptitude_score": aptitude,
    "communication_score": communication,
    "internship": internship
}])

# Predict placement
prediction = model.predict(student)

# Calculate placement probability
probability = model.predict_proba(student)

# Display result
print("\n----- PLACEMENT RESULT -----")

if prediction[0] == 1:
    print("Prediction: Likely to be placed")
else:
    print("Prediction: Less likely to be placed")

print("Placement Probability:",
      round(probability[0][1] * 100, 2), "%")
