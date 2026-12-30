import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

# Step 1: Load dataset
data = pd.read_csv("dataset/student_scores.csv")

# Step 2: Select input features and target
X = data[["study_hours", "attendance", "previous_grades"]]
y = data["final_score"]

# Step 3: Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Step 4: Create and train model
model = LinearRegression()
model.fit(X_train, y_train)

# Step 5: Make predictions
predictions = model.predict(X_test)

# Step 6: Evaluate model
print("MODEL TRAINING COMPLETED!")
print("Mean Absolute Error:", mean_absolute_error(y_test, predictions))
print("R2 Score:", r2_score(y_test, predictions))

# Step 7: Save trained model
joblib.dump(model, "student_score_model.pkl")

print("\nModel saved successfully!")