
import pandas as pd
import os

os.makedirs("outputs", exist_ok=True)

df = pd.read_csv("data/Salary_Analysis.csv")

# Define job roles and skills
roles = [
    "Data Scientist",
    "Data Engineer",
    "Data Analyst",
    "Machine Learning Engineer"
]

skills = [
    "Python",
    "SQL",
    "Excel",
    "AWS",
    "Spark",
    "Hadoop",
    "Tableau",
    "TensorFlow",
    "PyTorch"
]

results = []

for role in roles:

    role_df = df[
        df["Job Title"].str.contains(
            role, case=False, na=False, regex=False
        )
    ]

    for skill in skills:

        count = role_df["Job Description"].str.contains(
            skill,
            case=False,
            na=False,
            regex=False
        ).sum()

        results.append({
            "Job Role": role,
            "Skill": skill,
            "Job Count": count
        })

result_df = pd.DataFrame(results)

print("\nSKILL DEMAND BY JOB TITLE")
print(result_df)

result_df.to_csv(
    "outputs/skills_by_job_title.csv",
    index=False
)

print("\nSkills by job title analysis completed!")
