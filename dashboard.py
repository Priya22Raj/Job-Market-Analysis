

import streamlit as st
import pandas as pd
import plotly.express as px


st.set_page_config(
    page_title="Job Market Analysis",
    page_icon="📊",
    layout="wide"
)
st.markdown("""
<style>

/* Main dashboard heading */
h1 {
    background: linear-gradient(90deg, #818CF8, #C4B5FD, #2DD4BF);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    font-weight: 800;
}

/* Section headings */
h2, h3 {
    color: #C4B5FD !important;
}

/* KPI cards */
[data-testid="stMetric"] {
    background: linear-gradient(145deg, #1E293B, #172033);
    border: 1px solid #475569;
    border-radius: 18px;
    padding: 24px;
    box-shadow: 0 5px 15px rgba(0, 0, 0, 0.2);
}

/* KPI values */
[data-testid="stMetricValue"] {
    color: #2DD4BF !important;
    font-weight: 700;
}

/* KPI labels */
[data-testid="stMetricLabel"] {
    color: #C4B5FD !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #1E293B, #0F172A);
    border-right: 1px solid #334155;
}

/* Plotly charts */
[data-testid="stPlotlyChart"] {
    background-color: #1E293B;
    border: 1px solid #334155;
    border-radius: 16px;
    padding: 12px;
}

/* Horizontal dividers */
hr {
    border-color: #334155 !important;
}

</style>
""", unsafe_allow_html=True)
@st.cache_data
def load_data():
    return pd.read_csv("data/Deployment_Data.csv")

df = load_data()


# Sidebar Filters
st.sidebar.title("Dashboard Filters")

st.sidebar.markdown(
    "Customize your analysis using the filters below."
)

st.sidebar.divider()

# Job Title Filter
job_titles = ["All"] + sorted(
    df["Job Title"].dropna().unique().tolist()
)

selected_job = st.sidebar.selectbox(
    "Select Job Title",
    job_titles
)

# Industry Filter
industries = ["All"] + sorted(
    df["Industry"].dropna().unique().tolist()
)

selected_industry = st.sidebar.selectbox(
    "Select Industry",
    industries
)

# Location Filter
locations = ["All"] + sorted(
    df["Location"].dropna().unique().tolist()
)

selected_location = st.sidebar.selectbox(
    "Select Location",
    locations
)

# Apply filters
filtered_df = df.copy()

if selected_job != "All":
    filtered_df = filtered_df[
        filtered_df["Job Title"] == selected_job
    ]

if selected_industry != "All":
    filtered_df = filtered_df[
        filtered_df["Industry"] == selected_industry
    ]

if selected_location != "All":
    filtered_df = filtered_df[
        filtered_df["Location"] == selected_location
    ]


st.title("📊 Data Science Job Market Analysis")
st.markdown("""
Explore data science job opportunities, salary trends,
technical skill demand, industries, and job locations
through an interactive dashboard.
""")

st.caption(
    "Source: Historical US Glassdoor job postings | "
    "Salary: USD thousands per year"
)

st.divider()

# Dataset Overview
st.header("Dataset Overview")

col1, col2, col3 = st.columns(3)
col1.metric("Filtered Job Postings", len(filtered_df))
col2.metric("Companies", filtered_df["Company Name"].nunique())
col3.metric("Industries", filtered_df["Industry"].nunique())
# Salary Overview
st.header("Salary Overview")

col4, col5 = st.columns(2)
col4.metric(
    "Average Salary",
    f"${filtered_df['avg_salary'].mean():.2f}K"
)

col5.metric(
    "Highest Salary",
    f"${filtered_df['avg_salary'].max():.2f}K"
)

st.divider()

chart_col1, chart_col2 = st.columns(2)
chart_col3, chart_col4 = st.columns(2)

# Job Titles Chart
chart_col1.subheader("Most Common Job Titles")
top_jobs = (
    df["Job Title"]
    .value_counts()
    .head(10)
    .reset_index()
)

top_jobs.columns = ["Job Title", "Job Count"]

fig1 = px.bar(
    top_jobs,
    x="Job Count",
    y="Job Title",
    orientation="h",
    title="Top 10 Job Titles"
)
chart_col1.plotly_chart(fig1, width="stretch")
# Industry Chart
chart_col2.subheader("Industry-Wise Job Demand")

top_industries = (
    df["Industry"]
    .dropna()
    .value_counts()
    .head(10)
    .reset_index()
)

top_industries.columns = ["Industry", "Job Count"]

fig2 = px.bar(
    top_industries,
    x="Job Count",
    y="Industry",
    orientation="h",
    title="Top 10 Industries by Job Postings"
)

chart_col2.plotly_chart(fig2, width="stretch")

# Location Chart
chart_col3.subheader("Location-Wise Job Demand")

top_locations = (
    df["Location"]
    .dropna()
    .value_counts()
    .head(10)
    .reset_index()
)

top_locations.columns = ["Location", "Job Count"]

fig3 = px.bar(
    top_locations,
    x="Job Count",
    y="Location",
    orientation="h",
    title="Top 10 Locations by Job Postings"
)

chart_col3.plotly_chart(fig3, width="stretch")

# Technical Skills Analysis
st.divider()

chart_col4.subheader("Most Demanded Technical Skills")

skills = [
    "Python",
    "SQL",
    "Excel",
    "Machine Learning",
    "Deep Learning",
    "Tableau",
    "Power BI",
    "AWS",
    "Spark",
    "Hadoop",
    "TensorFlow",
    "PyTorch",
    "Java",
    "C++"
]

skill_results = []

for skill in skills:

    count = int(filtered_df[skill].sum())

    percentage = (
        count / len(filtered_df) * 100
        if len(filtered_df) > 0 else 0
    )

    skill_results.append({
        "Skill": skill,
        "Job_Count": count,
        "Percentage": round(percentage, 2)
    })

skills_df = pd.DataFrame(skill_results)

top_skills = (
    skills_df[skills_df["Job_Count"] > 0]
    .sort_values("Job_Count", ascending=False)
    .head(10)
    .sort_values("Job_Count")
)

if top_skills.empty:
   chart_col4.info("No matching technical skills found.")

else:
    fig4 = px.bar(
        top_skills,
        x="Job_Count",
        y="Skill",
        orientation="h",
        title="Top 10 Most Demanded Technical Skills",
        text="Percentage",
        color="Job_Count",
        color_continuous_scale="Blues",
        labels={"Job_Count": "Job Postings"}
    )

    fig4.update_traces(
        texttemplate="%{text:.2f}%",
        textposition="outside"
    )

    chart_col4.plotly_chart(fig4, width="stretch")


# Salary Comparison by Job Title
st.divider()

st.header("Average Salary by Job Title")

salary_df = df.dropna(
    subset=["avg_salary", "Job Title"]
)

top_salary = (
    salary_df.groupby("Job Title")["avg_salary"]
    .mean()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

top_salary = top_salary.sort_values(
    by="avg_salary",
    ascending=True
)

fig5 = px.bar(
    top_salary,
    x="avg_salary",
    y="Job Title",
    orientation="h",
    title="Top 10 Highest-Paying Job Titles",
    labels={
        "avg_salary": "Average Salary (USD Thousands/Year)",
        "Job Title": "Job Title"
    },
    text="avg_salary"
)

fig5.update_traces(
    texttemplate="$%{text:.2f}K",
    textposition="outside"
)

st.plotly_chart(fig5, width="stretch")


# Filtered Job Listings
st.divider()

st.header("Filtered Job Listings")

st.write("Explore job postings based on your selected filters.")

st.dataframe(
    filtered_df[
        [
            "Job Title",
            "Company Name",
            "Location",
            "Industry",
            "avg_salary"
        ]
    ],
    width="stretch"
)

# Key Insights
st.divider()
st.header("Key Market Insights")

if not filtered_df.empty:

    # Most common job title
    job_counts = filtered_df["Job Title"].value_counts()

    # Most active industry
    industry_counts = filtered_df["Industry"].value_counts()

    # Most active location
    location_counts = filtered_df["Location"].value_counts()

    # Average salary
    avg_salary = filtered_df["avg_salary"].mean()

    if not job_counts.empty:
        st.success(
            f"Most common job title: {job_counts.idxmax()} "
            f"with {job_counts.max()} job postings."
        )

    if not industry_counts.empty:
        st.info(
            f"Leading industry: {industry_counts.idxmax()} "
            f"with {industry_counts.max()} job postings."
        )

    if not location_counts.empty:
        st.info(
            f"Leading location: {location_counts.idxmax()} "
            f"with {location_counts.max()} job postings."
        )

    if pd.notna(avg_salary):
        st.info(
            f"Average estimated annual salary: "
            f"${avg_salary:.2f}K."
        )

    if not top_skills.empty:

        leading_skill = top_skills.loc[
            top_skills["Job_Count"].idxmax()
        ]

        st.success(
            f"Most mentioned technical skill: "
            f"{leading_skill['Skill']} "
            f"({leading_skill['Percentage']:.2f}% of postings)."
        )

else:
    st.warning("No job postings match the selected filters.")

# Career Recommendations
st.divider()
st.header("Career Recommendations")

st.markdown("""
- Build strong programming skills in Python.
- Learn SQL for database management and data analysis.
- Develop practical machine learning knowledge.
- Learn data visualization tools such as Tableau and Power BI.
- Build industry-oriented Data Science projects.
- Explore industries with higher employment demand.
- Compare salary estimates before targeting job roles.
""")

st.caption(
    "Recommendations are based on historical US job postings "
    "and general Data Science career skills. "
    "They do not represent current market conditions."
)
st.markdown("### About This Project")

st.write("""
This project analyzes data science job postings to identify
salary trends, in-demand technical skills, leading industries,
and employment opportunities.
""")

st.caption(
    "Project 01 | Job Market Analysis | Data Science Portfolio"
)
