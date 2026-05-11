import os
import pandas as pd
import matplotlib.pyplot as plt
os.makedirs("graphs", exist_ok=True)
df = pd.read_csv("Student_scores.csv")
print("First 5 rows:\n", df.head())
print("\nDataset shape:", df.shape)
print("\nColumn names:", df.columns)
print("\nMissing values:\n", df.isnull().sum())
print("\nDuplicate values:", df.duplicated().sum())
df = df.drop_duplicates()
df = df.dropna(subset=["WklyStudyHours"])
df["WklyStudyHours"] = df["WklyStudyHours"].replace({
    "< 5": 2,
    "5 - 10": 7,
    "> 10": 12
})
df["AverageScore"] = (
    df["MathScore"] +
    df["ReadingScore"] +
    df["WritingScore"]
) / 3

print("\nSummary statistics:\n", df.describe())
plt.figure(figsize=(8, 5))
plt.scatter(df["WklyStudyHours"], df["MathScore"])
plt.xlabel("Weekly Study Hours")
plt.ylabel("Math Score")
plt.title("Study Hours vs Math Score")
plt.grid()
plt.savefig("graphs/study_vs_math.png", bbox_inches="tight")
plt.show()

plt.figure(figsize=(8, 5))
plt.scatter(df["WklyStudyHours"], df["AverageScore"])
plt.xlabel("Weekly Study Hours")
plt.ylabel("Average Score")
plt.title("Study Hours vs Average Score")
plt.grid()
plt.savefig("graphs/study_vs_average.png", bbox_inches="tight")
plt.show()

correlation_math = df["WklyStudyHours"].corr(df["MathScore"])
correlation_avg = df["WklyStudyHours"].corr(df["AverageScore"])

print("\nCorrelation between Study Hours and Math Score:", correlation_math)
print("Correlation between Study Hours and Average Score:", correlation_avg)

gender_avg = df.groupby("Gender")["AverageScore"].mean()

print("\nAverage Score by Gender:\n", gender_avg)

plt.figure(figsize=(8, 5))
gender_avg.plot(kind="bar")
plt.xlabel("Gender")
plt.ylabel("Average Score")
plt.title("Average Score by Gender")
plt.grid()
plt.savefig("graphs/gender_vs_average_score.png", bbox_inches="tight")
plt.show()

parent_edu_avg = df.groupby("ParentEduc")["AverageScore"].mean()

print("\nAverage Score by Parent Education:\n", parent_edu_avg)

plt.figure(figsize=(10, 5))
parent_edu_avg.plot(kind="bar")
plt.xlabel("Parent Education")
plt.ylabel("Average Score")
plt.title("Parent Education vs Student Performance")
plt.xticks(rotation=45)
plt.grid()
plt.savefig("graphs/parent_education_vs_score.png", bbox_inches="tight")
plt.show()