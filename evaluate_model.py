
import pandas as pd
import joblib
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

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

# Step 5: Predict test data
predictions = model.predict(X_test)

# Step 6: Calculate evaluation metrics
mae = mean_absolute_error(y_test, predictions)
mse = mean_squared_error(y_test, predictions)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, predictions)

# Step 7: Display results
print("\n===== MODEL EVALUATION REPORT =====")

print(f"Mean Absolute Error (MAE): {mae:.2f}")
print(f"Mean Squared Error (MSE): {mse:.2f}")
print(f"Root Mean Squared Error (RMSE): {rmse:.2f}")
print(f"R2 Score: {r2:.4f}")

print("\n===== ACTUAL VS PREDICTED SCORES =====")

result = pd.DataFrame({
    "Actual Score": y_test.values,
    "Predicted Score": predictions
})

print(result.head(10))

print("\nModel Evaluation Completed Successfully!")

result.to_csv("evaluation_report.csv", index=False)

print("Evaluation report saved successfully!")