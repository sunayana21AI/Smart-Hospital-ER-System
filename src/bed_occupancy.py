import pandas as pd
import math


# Load dataset

df = pd.read_csv(
    "../data/patient_priority_analysis.csv"
)


# Admission assumption

admission_rate = 0.30

# Total patients

total_patients = len(df)

# Daily beds required

beds_required_daily = math.ceil(
    total_patients * admission_rate
)

# Weekly calculation

beds_required_weekly = (
    beds_required_daily * 7
)

# Create simulated day data
# because dataset does not have actual dates

days = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
]


df["Day"] = [
    days[i % 7]
    for i in range(len(df))
]



# Patients requiring admission

df["Admission_Required"] = (
    df["Treatment_Required"]
    .apply(
        lambda x: 1 if x == "Yes" else 0
    )
)


# Calculate occupancy by day

daily_occupancy = (
    df.groupby("Day")
    ["Admission_Required"]
    .sum()
)


# Find peak occupancy day

peak_day = daily_occupancy.idxmax()

peak_day_beds = daily_occupancy.max()

# Report

bed_report = pd.DataFrame({

    "Metric":[

        "Total Patients",

        "Beds Required Daily",

        "Beds Required Weekly",

        "Peak Occupancy Day",

        "Peak Day Beds"

    ],


    "Value":[

        total_patients,

        beds_required_daily,

        beds_required_weekly,

        peak_day,

        peak_day_beds

    ]

})



# Save report

bed_report.to_csv(
    "../data/bed_occupancy_report.csv",
    index=False
)



print("Bed Occupancy Analysis Completed\n")

print(bed_report)