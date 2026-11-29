
import pandas as pd
import os

os.makedirs("outputs", exist_ok=True)

df = pd.read_csv("data/Salary_Analysis.csv")

# Classify experience level
def classify_experience(title):

    title = str(title).lower()

    if any(word in title for word in [
        "senior", "sr.", "principal", "lead"
    ]):
        return "Senior Level"

    elif any(word in title for word in [
        "junior", "jr.", "entry", "associate"
    ]):
        return "Entry Level"

    elif any(word in title for word in [
        "manager", "director", "head"
    ]):
        return "Management Level"

    else:
        return "Other / Unclassified"


df["Experience Level"] = df["Job Title"].apply(
    classify_experience
)

# 1. Job postings by experience level
print("\n1. JOB POSTINGS BY EXPERIENCE LEVEL")

experience_count = df["Experience Level"].value_counts()
print(experience_count)

# 2. Average salary by experience level
print("\n2. AVERAGE SALARY BY EXPERIENCE LEVEL")

experience_salary = (
    df.dropna(subset=["avg_salary"])
    .groupby("Experience Level")["avg_salary"]
    .mean()
    .sort_values(ascending=False)
)

print(experience_salary)

# Save results
experience_count.to_csv(
    "outputs/experience_job_count.csv"
)

experience_salary.to_csv(
    "outputs/experience_salary.csv"
)

print("\nExperience analysis completed successfully!")
