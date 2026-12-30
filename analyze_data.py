import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv("dataset/student_scores.csv")

print("STUDENT DATASET")
print(data.head()) 
# Graph 1: Study Hours vs Final Score
plt.figure(figsize=(7, 5))
plt.scatter(data["study_hours"], data["final_score"])
plt.xlabel("Daily Study Hours")
plt.ylabel("Final Exam Score")
plt.title("Study Hours vs Final Exam Score")
plt.grid(True)
plt.savefig("study_hours_graph.png")
plt.close()

# Graph 2: Attendance vs Final Score
plt.figure(figsize=(7, 5))
plt.scatter(data["attendance"], data["final_score"])
plt.xlabel("Attendance Percentage")
plt.ylabel("Final Exam Score")
plt.title("Attendance vs Final Exam Score")
plt.grid(True)
plt.savefig("attendance_graph.png")
plt.close()

# Graph 3: Previous Grades vs Final Score
plt.figure(figsize=(7, 5))
plt.scatter(data["previous_grades"], data["final_score"])
plt.xlabel("Previous Grades")
plt.ylabel("Final Exam Score")
plt.title("Previous Grades vs Final Exam Score")
plt.grid(True)
plt.savefig("previous_grades_graph.png")
plt.close()

print("All 3 graphs saved successfully!")