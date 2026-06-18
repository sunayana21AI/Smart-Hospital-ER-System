import pandas as pd


# Load dataset

df = pd.read_csv(
    "../data/patient_priority_analysis.csv"
)



# Age statistics

mean_age = round(
    df["Age"].mean(),
    2
)


median_age = round(
    df["Age"].median(),
    2
)


std_age = round(
    df["Age"].std(),
    2
)



# Health statistics

avg_oxygen = round(
    df["Oxygen_Level"].mean(),
    2
)


avg_heart_rate = round(
    df["Heart_Rate"].mean(),
    2
)


avg_temperature = round(
    df["Temperature"].mean(),
    2
)



# Hospital statistics

avg_waiting = round(
    df["Waiting_Time"].mean(),
    2
)


max_waiting = df["Waiting_Time"].max()


min_waiting = df["Waiting_Time"].min()



# Create report

stats_report = pd.DataFrame({

    "Metric":[

        "Mean Age",

        "Median Age",

        "Age Standard Deviation",

        "Average Oxygen Level",

        "Average Heart Rate",

        "Average Temperature",

        "Average Waiting Time",

        "Maximum Waiting Time",

        "Minimum Waiting Time"

    ],


    "Value":[

        mean_age,

        median_age,

        std_age,

        avg_oxygen,

        avg_heart_rate,

        avg_temperature,

        avg_waiting,

        max_waiting,

        min_waiting

    ]

})



# Save report

stats_report.to_csv(
    "../data/statistical_analysis_report.csv",
    index=False
)



print("Statistical Analysis Completed\n")

print(stats_report)