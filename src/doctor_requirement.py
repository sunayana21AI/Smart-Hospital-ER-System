import pandas as pd
import math



# Load patient dataset

df = pd.read_csv(
    "../data/patient_priority_analysis.csv"
)



# Total patients

total_patients = len(df)



# Doctor capacity

patients_per_doctor = 20



# Doctors required daily

doctors_required_daily = math.ceil(
    total_patients / patients_per_doctor
)



# Convert arrival time into hour

df["Arrival_Hour"] = (
    pd.to_datetime(
        df["Arrival_Time"],
        format="%H:%M"
    )
    .dt.hour
)



# Find peak hour

hourly_patients = (
    df["Arrival_Hour"]
    .value_counts()
)



peak_hour = hourly_patients.idxmax()

peak_patients = hourly_patients.max()



# Doctors required in peak hour

doctors_required_peak = math.ceil(
    peak_patients / patients_per_doctor
)



# Create report

doctor_report = pd.DataFrame({

    "Metric":[

        "Total Patients",

        "Doctors Required Per Day",

        "Peak Hour",

        "Patients During Peak Hour",

        "Doctors Required During Peak Hour"

    ],


    "Value":[

        total_patients,

        doctors_required_daily,

        f"{peak_hour}:00",

        peak_patients,

        doctors_required_peak

    ]

})



# Save report

doctor_report.to_csv(
    "../data/doctor_requirement_report.csv",
    index=False
)



print("Doctor Requirement Analysis Completed\n")

print(doctor_report)