import streamlit as st
import pandas as pd
import plotly.express as px
import textwrap

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Job Market Analysis",
    page_icon="📊",
    layout="wide"
)

# CUSTOM CSS
st.markdown("""
<style>

h1 {
    background: linear-gradient(
        90deg, #818CF8, #C4B5FD, #2DD4BF
    );
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    font-weight: 800;
}

h2, h3 {
    color: #C4B5FD !important;
}

[data-testid="stMetric"] {
    background: linear-gradient(
        145deg, #1E293B, #172033
    );
    border: 1px solid #475569;
    border-radius: 18px;
    padding: 24px;
    box-shadow: 0 5px 15px rgba(0,0,0,0.2);
    transition: border-color 0.3s ease;
}

[data-testid="stMetric"]:hover {
    border-color: #818CF8;
}

[data-testid="stMetricValue"] {
    color: #2DD4BF !important;
    font-weight: 700;
}

[data-testid="stMetricLabel"] {
    color: #C4B5FD !important;
}

[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg, #1E293B, #0F172A
    );
    border-right: 1px solid #334155;
}

[data-testid="stPlotlyChart"] {
    background-color: #1E293B;
    border: 1px solid #334155;
    border-radius: 16px;
    padding: 0px;
}

hr {
    border-color: #334155 !important;
}

</style>
""", unsafe_allow_html=True)


# LOAD DATA
@st.cache_data
def load_data():
    return pd.read_csv("data/Deployment_Data.csv")


df = load_data()


# CLEAN COMPANY NAMES
df["Company Name"] = (
    df["Company Name"]
    .str.split("\n")
    .str[0]
    .str.strip()
)


# CHART STYLING FUNCTION
def style_chart(fig, color, height=450):

    
    fig.update_traces(
        marker_color=color,
        marker_line_width=0,
        cliponaxis=False,
        width=0.35
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#1E293B",
        plot_bgcolor="#1E293B",
        font=dict(
            color="#E2E8F0",
            size=12
        ),
        title_font=dict(
            color="#C4B5FD",
            size=16
        ),
        height=height,
        margin=dict(
            l=15,
            r=65,
            t=60,
            b=45
        ),
        showlegend=False,
        bargap=0.30,
        hoverlabel=dict(
            bgcolor="#334155",
            font_color="#F8FAFC"
        )
    )

    fig.update_xaxes(
        gridcolor="#334155",
        zeroline=False,
        rangemode="tozero"
    )

    fig.update_yaxes(
        showgrid=False,
        automargin=True,
        title_text=""
    )

    return fig


# SHORTEN LONG CHART LABELS
def short_label(value, length=32):
    return textwrap.shorten(
        str(value),
        width=length,
        placeholder="..."
    )


# SIDEBAR FILTERS
st.sidebar.title("Dashboard Filters")

st.sidebar.markdown(
    "Customize your analysis using the filters below."
)

st.sidebar.divider()

job_titles = ["All"] + sorted(
    df["Job Title"].dropna().unique().tolist()
)

selected_job = st.sidebar.selectbox(
    "Select Job Title",
    job_titles,
    key="job_filter"
)

industries = ["All"] + sorted(
    df["Industry"].dropna().unique().tolist()
)

selected_industry = st.sidebar.selectbox(
    "Select Industry",
    industries,
    key="industry_filter"
)

locations = ["All"] + sorted(
    df["Location"].dropna().unique().tolist()
)

selected_location = st.sidebar.selectbox(
    "Select Location",
    locations,
    key="location_filter"
)


# RESET FILTERS
def reset_filters():
    st.session_state.job_filter = "All"
    st.session_state.industry_filter = "All"
    st.session_state.location_filter = "All"


st.sidebar.button(
    "Reset All Filters",
    on_click=reset_filters,
    width="stretch"
)

st.sidebar.divider()

st.sidebar.caption(
    "Project 01 | Data Science Portfolio"
)


# APPLY FILTERS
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


# DASHBOARD HEADING
st.title("Data Science Job Market Analysis")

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


# DATASET OVERVIEW
st.header("Dataset Overview")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Filtered Job Postings",
    len(filtered_df)
)

col2.metric(
    "Companies",
    filtered_df["Company Name"].nunique()
)

col3.metric(
    "Industries",
    filtered_df["Industry"].nunique()
)


# SALARY OVERVIEW
st.header("Salary Overview")

col4, col5 = st.columns(2)

average_salary = filtered_df["avg_salary"].mean()
highest_salary = filtered_df["avg_salary"].max()

col4.metric(
    "Average Salary Estimate",
    f"${average_salary:.2f}K"
    if pd.notna(average_salary) else "N/A"
)

col5.metric(
    "Highest Salary Estimate",
    f"${highest_salary:.2f}K"
    if pd.notna(highest_salary) else "N/A"
)

st.divider()


# EMPTY DATA HANDLING
if filtered_df.empty:
    st.warning(
        "No job postings match the selected filters. "
        "Please change or reset your filters."
    )
    st.stop()


# CHART COLUMNS
chart_col1, chart_col2 = st.columns(2)


# JOB TITLE ANALYSIS
chart_col1.subheader("Most Common Job Titles")

top_jobs = (
    filtered_df["Job Title"]
    .value_counts()
    .head(10)
    .reset_index()
)

top_jobs.columns = ["Job Title", "Job Count"]

top_jobs = top_jobs.sort_values("Job Count")

top_jobs["Label"] = top_jobs["Job Title"].apply(
    short_label
)

fig1 = px.bar(
    top_jobs,
    x="Job Count",
    y="Job Title",
    orientation="h",
    title="Top Job Titles",
    text="Job Count"
)

fig1.update_yaxes(
    tickmode="array",
    tickvals=top_jobs["Job Title"],
    ticktext=top_jobs["Label"]
)

fig1.update_traces(
    textposition="outside"
)

fig1 = style_chart(fig1, "#818CF8")

chart_col1.plotly_chart(
    fig1,
    width="stretch",
    theme=None
)


# INDUSTRY ANALYSIS
chart_col2.subheader("Industry-Wise Job Demand")

top_industries = (
    filtered_df["Industry"]
    .dropna()
    .value_counts()
    .head(10)
    .reset_index()
)

top_industries.columns = ["Industry", "Job Count"]

top_industries = top_industries.sort_values(
    "Job Count"
)

top_industries["Label"] = top_industries[
    "Industry"
].apply(short_label)

fig2 = px.bar(
    top_industries,
    x="Job Count",
    y="Industry",
    orientation="h",
    title="Top Industries by Job Postings",
    text="Job Count"
)

fig2.update_yaxes(
    tickmode="array",
    tickvals=top_industries["Industry"],
    ticktext=top_industries["Label"]
)

fig2.update_traces(
    textposition="outside"
)

fig2 = style_chart(fig2, "#A78BFA")

chart_col2.plotly_chart(
    fig2,
    width="stretch",
    theme=None
)


# SECOND CHART ROW
chart_col3, chart_col4 = st.columns(2)


# LOCATION ANALYSIS
chart_col3.subheader("Location-Wise Job Demand")

top_locations = (
    filtered_df["Location"]
    .dropna()
    .value_counts()
    .head(10)
    .reset_index()
)

top_locations.columns = ["Location", "Job Count"]

top_locations = top_locations.sort_values(
    "Job Count"
)

fig3 = px.bar(
    top_locations,
    x="Job Count",
    y="Location",
    orientation="h",
    title="Top Locations by Job Postings",
    text="Job Count"
)

fig3.update_traces(
    textposition="outside"
)

fig3 = style_chart(fig3, "#38BDF8")

chart_col3.plotly_chart(
    fig3,
    width="stretch",
    theme=None
)


# TECHNICAL SKILLS ANALYSIS
chart_col4.subheader(
    "Most Demanded Technical Skills"
)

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

    if skill not in filtered_df.columns:
        continue

    count = int(filtered_df[skill].sum())

    percentage = (
        count / len(filtered_df) * 100
    )

    skill_results.append({
        "Skill": skill,
        "Job_Count": count,
        "Percentage": round(percentage, 2)
    })

skills_df = pd.DataFrame(
    skill_results,
    columns=["Skill", "Job_Count", "Percentage"]
)

top_skills = (
    skills_df[skills_df["Job_Count"] > 0]
    .sort_values("Job_Count", ascending=False)
    .head(10)
    .sort_values("Job_Count")
)

if top_skills.empty:

    chart_col4.info(
        "No matching technical skills found."
    )

else:

    fig4 = px.bar(
        top_skills,
        x="Job_Count",
        y="Skill",
        orientation="h",
        title="Top Technical Skills",
        text="Percentage",
        labels={
            "Job_Count": "Job Postings"
        }
    )

    fig4.update_traces(
        texttemplate="%{text:.2f}%",
        textposition="outside"
    )

    fig4 = style_chart(fig4, "#2DD4BF")

    chart_col4.plotly_chart(
        fig4,
        width="stretch",
        theme=None
    )


# SALARY COMPARISON
st.divider()

st.header("Average Salary by Job Title")

salary_df = filtered_df.dropna(
    subset=["avg_salary", "Job Title"]
)

top_salary = (
    salary_df.groupby("Job Title")["avg_salary"]
    .mean()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
    .sort_values("avg_salary")
)

if top_salary.empty:

    st.info("No salary estimates available.")

else:

    top_salary["Label"] = top_salary[
        "Job Title"
    ].apply(lambda x: short_label(x, 55))

    fig5 = px.bar(
        top_salary,
        x="avg_salary",
        y="Job Title",
        orientation="h",
        title="Highest Average Salary Estimates",
        text="avg_salary",
        labels={
            "avg_salary":
            "Average Salary (USD Thousands/Year)"
        }
    )

    fig5.update_yaxes(
        tickmode="array",
        tickvals=top_salary["Job Title"],
        ticktext=top_salary["Label"]
    )

    fig5.update_traces(
        texttemplate="$%{text:.2f}K",
        textposition="outside"
    )

    fig5 = style_chart(
        fig5,
        "#F472B6",
        height=550
    )

    st.plotly_chart(
        fig5,
        width="stretch",
        theme=None
    )

    st.caption(
        "Salary estimates are based on salary-range "
        "midpoints. Some job titles have very few "
        "postings."
    )


# FILTERED JOB LISTINGS
st.divider()

st.header("Filtered Job Listings")

st.write(
    "Explore and download job postings based "
    "on your selected filters."
)

display_df = filtered_df[
    [
        "Job Title",
        "Company Name",
        "Location",
        "Industry",
        "avg_salary"
    ]
].copy()

display_df = display_df.rename(
    columns={
        "avg_salary": "Average Salary ($K)"
    }
)

st.dataframe(
    display_df,
    width="stretch",
    hide_index=True,
    column_config={
        "Average Salary ($K)": st.column_config.NumberColumn(
            format="$%.2fK"
        )
    }
)


# DOWNLOAD FILTERED DATA
csv_data = display_df.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="Download Filtered Job Data",
    data=csv_data,
    file_name="filtered_job_market_data.csv",
    mime="text/csv"
)


# KEY MARKET INSIGHTS
st.divider()

st.header("Key Market Insights")

job_counts = filtered_df["Job Title"].value_counts()

industry_counts = filtered_df[
    "Industry"
].value_counts()

location_counts = filtered_df[
    "Location"
].value_counts()

if not job_counts.empty:

    st.success(
        f"Most common job title: "
        f"{job_counts.idxmax()} with "
        f"{job_counts.max()} job postings."
    )

if not industry_counts.empty:

    st.info(
        f"Leading industry: "
        f"{industry_counts.idxmax()} with "
        f"{industry_counts.max()} job postings."
    )

if not location_counts.empty:

    st.info(
        f"Leading location: "
        f"{location_counts.idxmax()} with "
        f"{location_counts.max()} job postings."
    )

if pd.notna(average_salary):

    st.info(
        f"Average estimated annual salary: "
        f"${average_salary:.2f}K."
    )

if not top_skills.empty:

    leading_skill = top_skills.loc[
        top_skills["Job_Count"].idxmax()
    ]

    st.success(
        f"Most mentioned technical skill: "
        f"{leading_skill['Skill']} "
        f"({leading_skill['Percentage']:.2f}% "
        f"of postings)."
    )


# CAREER RECOMMENDATIONS
st.divider()

st.header("Career Recommendations")

st.markdown("""
- Build strong programming skills in Python.
- Learn SQL for database management and data analysis.
- Develop practical machine learning knowledge.
- Learn Tableau and Power BI for data visualization.
- Build industry-oriented Data Science projects.
- Explore industries with higher employment demand.
- Compare salary estimates before targeting job roles.
""")

st.caption(
    "Recommendations are based on historical US "
    "job postings and general Data Science career "
    "skills. They do not represent current "
    "market conditions."
)


# ABOUT PROJECT
st.divider()

st.header("About This Project")

st.write("""
This project analyzes historical data science job postings
to identify salary trends, in-demand technical skills,
leading industries, and employment opportunities.

Built using Python, Pandas, Plotly and Streamlit.
""")

st.markdown(
    "[View GitHub Repository]"
    "(https://github.com/Priya22Raj/Job-Market-Analysis)"
)

st.divider()

st.markdown(
    """
    <p style="
        text-align:center;
        color:#818CF8;
        font-size:14px;
    ">
        Designed and Developed by Priya Raj |
        Data Science Portfolio | 
    </p>
    """,
    unsafe_allow_html=True
)
