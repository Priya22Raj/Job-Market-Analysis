
import pandas as pd
import matplotlib.pyplot as plt
import os

# Create output folder
os.makedirs("outputs", exist_ok=True)

# Load salary dataset
df = pd.read_csv("data/Salary_Analysis.csv")

# Remove missing salary records
df = df.dropna(subset=["avg_salary"])

# CHART 1: Top 10 highest-paying job titles
top_salary = (
    df.groupby("Job Title")["avg_salary"]
    .mean()
    .sort_values(ascending=False)
    .head(10)
    .sort_values()
)

plt.figure(figsize=(12, 7))
top_salary.plot(kind="barh")
plt.title("Top 10 Highest-Paying Job Titles")
plt.xlabel("Average Salary (USD thousands/year)")
plt.ylabel("Job Title")
plt.tight_layout()
plt.savefig("outputs/top_salary_jobs.png")
plt.show()

# CHART 2: Most common job titles
top_jobs = df["Job Title"].value_counts().head(10).sort_values()

plt.figure(figsize=(12, 7))
top_jobs.plot(kind="barh")
plt.title("Top 10 Most Common Job Titles")
plt.xlabel("Number of Job Postings")
plt.ylabel("Job Title")
plt.tight_layout()
plt.savefig("outputs/most_common_jobs.png")
plt.show()

print("Both salary charts created successfully!")
