import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os


# Create charts folder

os.makedirs(
    "../charts",
    exist_ok=True
)


# Load dataset

df = pd.read_csv(
    "../data/patient_priority_analysis.csv"
)

# 1. Patient Age Distribution

plt.figure(figsize=(8,5))

sns.histplot( df["Age"],bins=20)

plt.title(
    "Patient Age Distribution"
)

plt.xlabel(
    "Age"
)

plt.ylabel(
    "Number of Patients"
)

plt.savefig(
    "../charts/age_distribution.png"
)

plt.close()

# 2. Oxygen Level Distribution

plt.figure(figsize=(8,5))


sns.histplot(
    df["Oxygen_Level"],
    bins=20
)


plt.title(
    "Oxygen Level Distribution"
)


plt.savefig(
    "../charts/oxygen_distribution.png"
)


plt.close()

# 3. Priority Category Distribution

plt.figure(figsize=(7,5))


sns.countplot(
    data=df,
    x="Priority_Category"
)


plt.title(
    "Priority Category Distribution"
)


plt.xticks(
    rotation=30
)


plt.savefig(
    "../charts/priority_distribution.png"
)


plt.close()


# 4. Hourly Patient Arrivals

df["Arrival_Hour"] = (
    pd.to_datetime(
        df["Arrival_Time"],
        format="%H:%M"
    )
    .dt.hour
)



hourly = (
    df["Arrival_Hour"]
    .value_counts()
    .sort_index()
)



plt.figure(figsize=(10,5))


sns.lineplot(
    x=hourly.index,
    y=hourly.values
)


plt.title(
    "Hourly Patient Arrivals"
)


plt.xlabel(
    "Hour"
)


plt.ylabel(
    "Patients"
)


plt.savefig(
    "../charts/hourly_arrivals.png"
)


plt.close()

# 5. Waiting Time Analysis

plt.figure(figsize=(8,5))


sns.histplot(
    df["Waiting_Time"],
    bins=20
)


plt.title(
    "Waiting Time Analysis"
)


plt.savefig(
    "../charts/waiting_time_analysis.png"
)


plt.close()

# 6. Bed Occupancy Analysis


df["Admission"] = (
    df["Treatment_Required"]
    .apply(
        lambda x: 1 if x=="Yes" else 0
    )
)



bed_data = (
    df["Admission"]
    .value_counts()
)



plt.figure(figsize=(6,5))


sns.barplot(
    x=bed_data.index,
    y=bed_data.values
)


plt.title(
    "Bed Occupancy Analysis"
)


plt.xlabel(
    "Admission Status"
)


plt.ylabel(
    "Patients"
)


plt.savefig(
    "../charts/bed_occupancy_analysis.png"
)


plt.close()



print(
    "All charts generated successfully!"
)