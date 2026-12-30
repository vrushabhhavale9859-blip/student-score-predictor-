
import pandas as pd
import joblib
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split

# Step 1: Load dataset
data = pd.read_csv("dataset/student_scores.csv")

# Step 2: Select features and target
X = data[["study_hours", "attendance", "previous_grades"]]
y = data["final_score"]


# Step 3: Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Step 4: Load trained model
model = joblib.load("student_score_model.pkl")

# Step 5: Predict scores
predictions = model.predict(X_test)

# Step 6: Actual vs Predicted graph
plt.figure(figsize=(8, 5))

plt.scatter(
    y_test,
    predictions,
    alpha=0.7,
    label="Predictions"
)

# Perfect prediction reference line
plt.plot(
    [0, 100],
    [0, 100],
    linestyle="--",
    label="Perfect Prediction"
)

plt.xlabel("Actual Exam Scores")
plt.ylabel("Predicted Exam Scores")
plt.title("Actual vs Predicted Student Scores")
plt.legend()
plt.grid(True)

# Save graph
plt.savefig("actual_vs_predicted.png")
plt.close()

print("Actual vs Predicted Graph Created Successfully!")
import os

print("Current folder:", os.getcwd())
print("Image created:", os.path.exists("actual_vs_predicted.png"))