
import pandas as pd
import matplotlib.pyplot as plt
import os

os.makedirs("outputs", exist_ok=True)

# Load skill analysis
df = pd.read_csv("outputs/skill_demand.csv")

# Select top 10 skills
top_skills = df.head(10).sort_values(
    by="Job_Count"
)

# Create bar chart
plt.figure(figsize=(11, 7))

plt.barh(
    top_skills["Skill"],
    top_skills["Job_Count"]
)

plt.title("Top 10 Most Demanded Data Science Skills")
plt.xlabel("Number of Job Postings")
plt.ylabel("Technical Skills")

plt.tight_layout()

# Save chart
plt.savefig("outputs/top_skills.png")

plt.show()

print("Skills visualization completed successfully!")
