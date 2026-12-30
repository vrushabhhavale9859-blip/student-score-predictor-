
import pandas as pd
import numpy as np
import os

# Step 1: Generate sample student data
np.random.seed(42)

number_of_students = 300

study_hours = np.random.uniform(1, 10, number_of_students)

attendance = np.random.uniform(50, 100, number_of_students)

previous_grades = np.random.uniform(30, 100, number_of_students)

# Step 2: Generate final exam scores
noise = np.random.normal(0, 5, number_of_students)

final_scores = (
    10
    + study_hours * 4
    + attendance * 0.25
    + previous_grades * 0.35
    + noise
)

# Keep scores between 0 and 100
final_scores = np.clip(final_scores, 0, 100)

# Step 3: Create DataFrame
data = pd.DataFrame({
    "study_hours": study_hours,
    "attendance": attendance,
    "previous_grades": previous_grades,
    "final_score": final_scores
})

# Step 4: Save dataset
os.makedirs("dataset", exist_ok=True)

data.to_csv(
    "dataset/student_scores.csv",
    index=False
)

# Step 5: Display results
print("Student Dataset Created Successfully!")

print("\nFirst 5 Student Records:")
print(data.head())

print("\nDataset Information:")
print(data.info())

print("\nTotal Students:", len(data))
