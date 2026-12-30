import joblib
import pandas as pd

# Step 1: Load trained model
model = joblib.load("student_score_model.pkl")

# Step 2: Enter student information
study_hours = float(input("Enter daily study hours: "))
attendance = float(input("Enter attendance percentage: "))
previous_grades = float(input("Enter previous grades: "))

# Step 3: Prepare input data
student_data = pd.DataFrame({
    "study_hours": [study_hours],
    "attendance": [attendance],
    "previous_grades": [previous_grades]
})

# Step 4: Predict final exam score
prediction = model.predict(student_data)

# Step 5: Display result
print("\nStudent Exam Score Prediction")
print("Predicted Final Score:", round(prediction[0], 2))