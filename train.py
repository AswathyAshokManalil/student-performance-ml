import numpy as np
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

# Generate dataset
np.random.seed(42)

n = 200

study_hours = np.random.uniform(1, 10, n)
attendance = np.random.uniform(40, 100, n)
previous_marks = np.random.uniform(20, 100, n)

result = []

for i in range(n):

    score = (
        study_hours[i] * 5
        + attendance[i] * 0.3
        + previous_marks[i] * 0.4
    )

    result.append("Pass" if score >= 65 else "Fail")

df = pd.DataFrame({
    "study_hours": study_hours,
    "attendance": attendance,
    "previous_marks": previous_marks,
    "result": result
})

df.to_csv("dataset/students.csv", index=False)

# Separate features and target
X = df[["study_hours", "attendance", "previous_marks"]]
y = df["result"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Train model
model = LogisticRegression()

model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)

# Evaluation
accuracy = accuracy_score(y_test, y_pred)

print("Model Accuracy:", accuracy)

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# Save model
joblib.dump(model, "student_model.pkl")

print("\nModel saved successfully!")