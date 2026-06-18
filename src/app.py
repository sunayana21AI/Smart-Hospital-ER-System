import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns



# Page config

st.set_page_config(
    page_title="Smart Hospital Analytics",
    layout="wide"
)



# Title

st.title(
    "🏥 Smart Hospital Emergency Room Analytics Dashboard"
)



# Load data


df = pd.read_csv(
    "data/patient_priority_analysis.csv"
)



kpi = pd.read_csv(
    "data/hospital_kpi_report.csv"
)

# KPI CARDS



st.subheader(
    "Hospital KPIs"
)



col1, col2, col3 = st.columns(3)


col1.metric(

    "Total Patients",

    len(df)

)



col2.metric(

    "Critical Patients",

    df["Priority_Category"]
    .value_counts()
    .get(
        "Critical",
        0
    )

)



col3.metric(

    "Average Waiting Time",

    round(
        df["Waiting_Time"].mean(),
        2
    )

)

# Priority Chart



st.subheader(
    "Patient Priority Distribution"
)



fig, ax = plt.subplots()


sns.countplot(

    data=df,

    x="Priority_Category",

    ax=ax

)



plt.xticks(
    rotation=30
)


st.pyplot(fig)

# Age Distribution

st.subheader(
    "Age Distribution"
)



fig, ax = plt.subplots()


sns.histplot(

    df["Age"],

    bins=20,

    ax=ax

)



st.pyplot(fig)

# Peak Hour Analysis


st.subheader(
    "Patient Arrival Trend"
)



df["Hour"] = (

    pd.to_datetime(

        df["Arrival_Time"],

        format="%H:%M"

    )

    .dt.hour

)



hourly = (

    df["Hour"]

    .value_counts()

    .sort_index()

)



fig, ax = plt.subplots()


sns.lineplot(

    x=hourly.index,

    y=hourly.values,

    ax=ax

)



ax.set_xlabel(
    "Hour"
)


ax.set_ylabel(
    "Patients"
)


st.pyplot(fig)

# Waiting Time

st.subheader(
    "Waiting Time Analysis"
)



fig, ax = plt.subplots()


sns.histplot(

    df["Waiting_Time"],

    bins=20,

    ax=ax

)



st.pyplot(fig)



st.success(
    "Dashboard Loaded Successfully!"
)