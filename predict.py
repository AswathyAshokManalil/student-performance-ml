import joblib
import pandas as pd

# Load trained model
model = joblib.load("student_model.pkl")

# New student data
new_student = pd.DataFrame({
    "study_hours": [6],
    "attendance": [85],
    "previous_marks": [75]
})

# Make prediction
prediction = model.predict(new_student)

# Display result
print("Student Details:")
print(new_student)

print("\nPredicted Result:", prediction[0])