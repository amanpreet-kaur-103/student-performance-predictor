import pandas as pd

df = pd.read_csv("Student_Performance.csv")

print("Missing values in each column:")
print(df.isnull().sum())

# Fill missing numbers with column average
df.fillna(df.mean(numeric_only=True), inplace=True)

print("\nAfter cleaning - missing values:")
print(df.isnull().sum())

# Save cleaned data
df.to_csv("cleaned_student.csv", index=False)
print("\nCleaned data saved as cleaned_student.csv")