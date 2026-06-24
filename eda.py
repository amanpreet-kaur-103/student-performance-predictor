import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("cleaned_student.csv")

# Chart 1: Hours Studied vs Exam Score
plt.figure(figsize=(8,5))
plt.scatter(df["Hours Studied"], df["Performance Index"], color="blue", alpha=0.5)
plt.xlabel("Hours Studied")
plt.ylabel("Performance Index (Score)")
plt.title("Hours Studied vs Exam Score")
plt.savefig("chart1_hours_vs_score.png")
plt.show()

# Chart 2: Score Distribution
plt.figure(figsize=(8,5))
plt.hist(df["Performance Index"], bins=20, color="green", edgecolor="black")
plt.xlabel("Performance Index")
plt.ylabel("Number of Students")
plt.title("Distribution of Exam Scores")
plt.savefig("chart2_score_distribution.png")
plt.show()

# Chart 3: Correlation Heatmap
plt.figure(figsize=(8,6))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm")
plt.title("Correlation Between All Factors")
plt.savefig("chart3_correlation_heatmap.png")
plt.show()

print("All charts saved")