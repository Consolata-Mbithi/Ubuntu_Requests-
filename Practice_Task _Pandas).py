import pandas as pd

# 1. Create a DataFrame with 3 students
data = {
    "Name": ["Alice", "Bob", "Charlie"],
    "Age": [20, 22, 19],
    "Grade": [45, 67, 85]
}

df = pd.DataFrame(data)
print("Original DataFrame:\n", df)

# 2. Add a column "Passed" where Grade > 50
df["Passed"] = df["Grade"] > 50
print("\nWith 'Passed' column:\n", df)

# 3. Filter and display only students who passed
passed_students = df[df["Passed"] == True]
print("\nStudents who passed:\n", passed_students)
