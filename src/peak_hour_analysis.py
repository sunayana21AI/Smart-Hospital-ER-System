import pandas as pd


# Load dataset

df = pd.read_csv(
    "../data/patient_priority_analysis.csv"
)



# Convert arrival time to hour

df["Arrival_Hour"] = (
    pd.to_datetime(
        df["Arrival_Time"],
        format="%H:%M"
    )
    .dt.hour
)



# Hourly patient count

hourly_stats = (
    df["Arrival_Hour"]
    .value_counts()
    .sort_index()
)



# Complete 24 hours data

hourly_stats = (
    hourly_stats
    .reindex(
        range(24),
        fill_value=0
    )
)



# Busiest hour

busiest_hour = (
    hourly_stats
    .idxmax()
)



busiest_patient_count = (
    hourly_stats
    .max()
)



# Least busy hour

least_busy_hour = (
    hourly_stats
    .idxmin()
)



least_busy_patient_count = (
    hourly_stats
    .min()
)



# Average patients per hour

average_patients_hour = round(
    hourly_stats.mean(),
    2
)



# Create hourly report

hourly_report = pd.DataFrame({

    "Hour":

    hourly_stats.index,


    "Patient_Count":

    hourly_stats.values

})



# Save hourly statistics

hourly_report.to_csv(
    "../data/hourly_patient_statistics.csv",
    index=False
)



# Summary report

peak_report = pd.DataFrame({

    "Metric":[

        "Busiest Hour",

        "Patients in Busiest Hour",

        "Least Busy Hour",

        "Patients in Least Busy Hour",

        "Average Patients Per Hour"

    ],


    "Value":[

        f"{busiest_hour}:00",

        busiest_patient_count,

        f"{least_busy_hour}:00",

        least_busy_patient_count,

        average_patients_hour

    ]

})



peak_report.to_csv(
    "../data/peak_hour_report.csv",
    index=False
)



print("Peak Hour Analysis Completed\n")

print(peak_report)