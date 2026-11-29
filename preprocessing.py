import pandas as pd

df = pd.read_csv("student_data.csv")

# Check missing values
print("Missing values:")
print(df.isnull().sum())

# Check duplicate records
print("Duplicate records:")
print(df.duplicated().sum())

# Display cleaned dataset
print(df)
X = df.drop("final_score", axis=1)
y = df["final_score"]

print("Input features:")
print(X)

print("Target:")
print(y)
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Training data:", X_train.shape)
print("Testing data:", X_test.shape)
from sklearn.linear_model import LinearRegression

model = LinearRegression()

model.fit(X_train, y_train)

print("Model trained successfully!")
y_pred = model.predict(X_test)

print("Actual scores:")
print(y_test.values)

print("Predicted scores:")
print(y_pred)
from sklearn.metrics import mean_absolute_error, r2_score

mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("Mean Absolute Error:", mae)
print("R2 Score:", r2)
new_student = pd.DataFrame({
    "study_hours": [6],
    "attendance": [90],
    "previous_marks": [85],
    "assignment_completion": [90]
})

prediction = model.predict(new_student)

print("Predicted final score:", prediction[0])
import pickle

with open("student_model.pkl", "wb") as file:
    pickle.dump(model, file)

print("Model saved successfully!")
