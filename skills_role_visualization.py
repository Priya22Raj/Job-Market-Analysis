
import pandas as pd
import matplotlib.pyplot as plt
import os

os.makedirs("outputs", exist_ok=True)

df = pd.read_csv("outputs/skills_by_job_title.csv")

# Select top skills for comparison
selected_skills = [
    "Python",
    "SQL",
    "Excel",
    "AWS",
    "Spark",
    "Tableau",
    "TensorFlow",
    "PyTorch"
]

df = df[df["Skill"].isin(selected_skills)]

# Create grouped bar chart
pivot_df = df.pivot(
    index="Skill",
    columns="Job Role",
    values="Job Count"
)

pivot_df.plot(
    kind="bar",
    figsize=(13, 7)
)

plt.title("Technical Skills Demand by Job Role")
plt.xlabel("Technical Skills")
plt.ylabel("Number of Job Postings")
plt.xticks(rotation=45)
plt.legend(title="Job Role")
plt.tight_layout()

plt.savefig("outputs/skills_by_job_role.png")
plt.show()

print("Job role visualization completed!")
