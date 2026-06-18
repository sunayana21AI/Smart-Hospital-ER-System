import pandas as pd
import math



# Load dataset

df = pd.read_csv(
    "../data/patient_priority_analysis.csv"
)

# KPI Calculations

# Total patients

total_patients = len(df)



# Critical patients

critical_patients = (
    df["Priority_Category"]
    .value_counts()
    .get(
        "Critical",
        0
    )
)

# Average waiting time

average_waiting_time = round(
    df["Waiting_Time"].mean(),
    2
)

# Bed Utilization

total_beds = 500


beds_used = math.ceil(
    total_patients * 0.30
)


bed_utilization = round(
    (beds_used / total_beds) * 100,
    2
)

# Doctor Utilization

total_doctors = 100


patients_per_doctor = 20


doctors_required = math.ceil(
    total_patients / patients_per_doctor
)



doctor_utilization = round(
    (doctors_required / total_doctors) * 100,
    2
)

# Create KPI Report


kpi_report = pd.DataFrame({

    "KPI":[

        "Total Patients",

        "Critical Patients",

        "Average Waiting Time",

        "Bed Utilization Rate",

        "Doctor Utilization Rate"

    ],


    "Value":[

        total_patients,

        critical_patients,

        average_waiting_time,

        f"{bed_utilization}%",

        f"{doctor_utilization}%"

    ]

})



# Save report

kpi_report.to_csv(
    "../data/hospital_kpi_report.csv",
    index=False
)



print(
    "Hospital KPI Dashboard Generated\n"
)


print(kpi_report)