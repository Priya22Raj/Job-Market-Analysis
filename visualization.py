
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/Cleaned_DS_Jobs.csv")

# Create output folder if it doesn't exist
import os
os.makedirs("outputs", exist_ok=True)

# CHART 1: Top 10 job titles
top_jobs = df["job_simp"].value_counts().head(10)

plt.figure(figsize=(10, 5))
top_jobs.plot(kind="bar")
plt.title("Top 10 Data Science Job Titles")
plt.xlabel("Job Title")
plt.ylabel("Number of Job Postings")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("outputs/top_job_titles.png")
plt.show()

# CHART 2: Most demanded skills
skills = [
    "python", "excel", "hadoop",
    "spark", "aws", "tableau", "big_data"
]

skill_counts = df[skills].sum().sort_values(ascending=False)

plt.figure(figsize=(9, 5))
skill_counts.plot(kind="bar", color="orange")
plt.title("Most Demanded Technical Skills")
plt.xlabel("Skills")
plt.ylabel("Number of Job Postings")
plt.tight_layout()
plt.savefig("outputs/top_skills.png")
plt.show()

# CHART 3: Salary distribution
plt.figure(figsize=(9, 5))
plt.hist(df["avg_salary"], bins=15, edgecolor="black")
plt.title("Salary Distribution")
plt.xlabel("Average Salary (USD thousands/year)")
plt.ylabel("Number of Job Postings")
plt.tight_layout()
plt.savefig("outputs/salary_distribution.png")
plt.show()

print("All three charts created successfully!")
