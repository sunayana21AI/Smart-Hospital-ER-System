import pandas as pd



# Load priority dataset

df = pd.read_csv(
    "../data/patient_priority_analysis.csv"
)



# Count critical patients

critical_patients = (
    df["Priority_Category"]
    .value_counts()
    .get(
        "Critical",
        0
    )
)



# Alert system function

def generate_alert(count):

    if count < 20:

        return "Green"


    elif count >= 20 and count <= 50:

        return "Yellow"


    elif count > 50 and count <= 100:

        return "Orange"


    else:

        return "Red"



# Current alert

alert_level = generate_alert(
    critical_patients
)



# Create report

alert_report = pd.DataFrame({

    "Metric":[

        "Critical Patients",

        "Current Emergency Alert Level"

    ],


    "Value":[

        critical_patients,

        alert_level

    ]

})



# Save report

alert_report.to_csv(
    "../data/emergency_alert_report.csv",
    index=False
)



print("Emergency Alert System Completed\n")

print(alert_report)