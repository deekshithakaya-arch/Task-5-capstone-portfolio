import streamlit as st

st.set_page_config(
    page_title="Data Analyst Internship Capstone Portfolio",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Data Analyst Internship Capstone Portfolio")

st.header("📌 Project Overview")

st.write("This portfolio showcases all tasks completed during my Data Analyst Internship using the Superstore Sales Dataset.")

st.header("📂 Dataset Information")

dataset_columns = [
    "Ship Mode",
    "Segment",
    "Country",
    "City",
    "State",
    "Postal Code",
    "Region",
    "Category",
    "Sub-Category",
    "Sales",
    "Quantity",
    "Discount",
    "Profit"
]

for col in dataset_columns:
    st.write("✔", col)

st.header("✅ Task 1: Data Immersion & Wrangling")

task1 = [
    "Data Profiling",
    "Missing Value Detection",
    "Duplicate Checking",
    "Data Type Validation",
    "Outlier Detection",
    "Feature Engineering",
    "Data Dictionary Creation",
    "Cleaned Dataset Generation"
]

for item in task1:
    st.write("✔", item)

st.header("📈 Task 2: Exploratory Data Analysis & Business Intelligence")

task2 = [
    "Sales Analysis",
    "Profit Analysis",
    "Region Analysis",
    "Category Analysis",
    "State Analysis",
    "Sales Distribution",
    "Profit Distribution",
    "Region-wise Sales",
    "Category-wise Sales",
    "Category-wise Profit",
    "Top 10 States by Sales",
    "Sales vs Profit Analysis"
]

for item in task2:
    st.write("✔", item)

st.header("📊 Task 3: Deep-Dive Analysis & Interactive Dashboarding")

task3 = [
    "KPI Metrics",
    "Region-wise Dashboard",
    "Category-wise Dashboard",
    "Segment Dashboard",
    "Sales & Profit Dashboard",
    "Business Insights Generation"
]

for item in task3:
    st.write("✔", item)

st.header("📖 Task 4: Data Storytelling & Statistical Validation")

task4 = [
    "Sales by Category",
    "Profit by Category",
    "Sales by Region",
    "Customer Segment Analysis",
    "Ship Mode Analysis",
    "Correlation Heatmap",
    "Hypothesis Testing",
    "Business Recommendations"
]

for item in task4:
    st.write("✔", item)

st.header("🛠 Skills Demonstrated")

skills = [
    "Python",
    "Pandas",
    "NumPy",
    "Matplotlib",
    "Seaborn",
    "Data Cleaning",
    "Data Wrangling",
    "Exploratory Data Analysis",
    "Dashboard Development",
    "Business Intelligence",
    "Statistical Analysis",
    "Data Storytelling"
]

for skill in skills:
    st.write("✔", skill)

st.header("🎓 Key Learnings")

learnings = [
    "Learned end-to-end data analytics workflow",
    "Improved Python programming skills",
    "Built interactive dashboards",
    "Generated business insights from data",
    "Performed statistical validation",
    "Enhanced data visualization skills"
]

for learning in learnings:
    st.write("✔", learning)


st.header("🔗 GitHub Repository Links")
st.write("Task 1: https://github.com/deekshithakaya-arch/Apexplanet-task_1")
st.write("Task 2: https://github.com/deekshithakaya-arch/Task2-EdA-Business-Intelligence/tree/main")
st.write("Task 3: https://github.com/deekshithakaya-arch/Task3-DeepDive-Analysis-Interactive-Dashboarding/tree/main")
st.write("Task 4: https://github.com/deekshithakaya-arch/Task4-Data-Storytelling-and-Statistical_Validation/tree/main")

st.header("🏁 Conclusion")

st.success(
    "Successfully completed all internship tasks and developed practical experience in Data Analytics, Business Intelligence, Dashboarding, and Data Storytelling."
)