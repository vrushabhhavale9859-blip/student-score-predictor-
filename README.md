
# Student Exam Score Predictor 🎓

## Project Overview

Student Exam Score Predictor is a Machine Learning based application that predicts a student's final examination score using study hours, attendance percentage and previous grades.

The project uses Linear Regression to estimate student exam performance and Streamlit to provide an interactive web interface.

Live Demo:- https://student-exam-score-predictor-lk4pcncnckmuizhvpgahxz.streamlit.app/


## Project Objectives

- Predict student final examination scores.
- Analyze student academic information.
- Understand the relationship between study hours and exam performance.
- Evaluate Machine Learning model performance.
- Display predictions through an interactive dashboard.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Streamlit
- Joblib

## Machine Learning Algorithm

Linear Regression

### Input Features

1. Daily Study Hours
2. Attendance Percentage
3. Previous Grades

### Output

Predicted Final Examination Score (0–100).

## Project Structure

Student_Score_Prediction/
│
├── dataset/
│   └── student_scores.csv
│
├── create_dataset.py
├── analyze_data.py
├── train_model.py
├── test_model.py
├── evaluate_model.py
├── visualize_results.py
├── app.py
├── student_score_model.pkl
├── evaluation_report.csv
└── README.md

## Model Evaluation Results

| Metric | Result |
|---|---:|
| MAE | 4.28 |
| MSE | 27.91 |
| RMSE | 5.28 |
| R2 Score | 0.8231 |

## How to Run the Project

### 1. Clone the repository

git clone YOUR_GITHUB_REPOSITORY_URL

### 2. Open project folder

cd Student_Score_Prediction

### 3. Create virtual environment

python -m venv .venv

### 4. Activate virtual environment

Windows PowerShell:

.\.venv\Scripts\Activate.ps1

### 5. Install required libraries

python -m pip install numpy pandas scikit-learn streamlit joblib matplotlib

### 6. Train the model

python train_model.py

### 7. Run Streamlit application

python -m streamlit run app.py

## Dataset Information

This educational project uses a synthetically generated dataset containing 300 student records.

The dataset is generated using Python and NumPy. It is intended for learning and demonstration, not for making real academic decisions.

## Conclusion

The Student Exam Score Predictor demonstrates how Machine Learning can be used to estimate examination scores based on student-related input features.

The project provides experience in data generation, data analysis, model training, model evaluation and web application development.

## Author

Your Name

## Project Type

Academic Machine Learning Project
