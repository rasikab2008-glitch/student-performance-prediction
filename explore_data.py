import pandas as pd

df = pd.read_csv("student_data.csv")

print("First five records:")
print(df.head())

print("\nDataset information:")
print(df.info())

print("\nStatistical summary:")
print(df.describe())
