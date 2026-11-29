import pandas as pd

data = {
    "study_hours": [2, 3, 4, 5, 6, 1, 7, 3, 5, 8],
    "attendance": [60, 70, 80, 85, 90, 50, 95, 65, 88, 98],
    "previous_marks": [45, 55, 65, 75, 85, 35, 90, 50, 80, 95],
    "assignment_completion": [50, 60, 75, 80, 90, 40, 95, 55, 85, 100],
    "final_score": [40, 50, 65, 72, 85, 30, 95, 45, 82, 98]
}

df = pd.DataFrame(data)

df.to_csv("student_data.csv", index=False)

print(df)
print("Dataset created successfully!")
