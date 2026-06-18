import pandas as pd
import math



# Load patient dataset

df = pd.read_csv(
    "../data/patient_priority_analysis.csv"
)


# Previous Day Analysis


total_patients = len(df)



# Doctor calculation

patients_per_doctor = 20


current_doctors = math.ceil(
    total_patients / patients_per_doctor
)



# Bed calculation

admission_rate = 0.30


current_beds = math.ceil(
    total_patients * admission_rate
)

# Forecasting
# Assume next day trend changes by 5%

growth_factor = 1.05



predicted_patients = math.ceil(
    total_patients * growth_factor
)



predicted_doctors = math.ceil(
    predicted_patients / patients_per_doctor
)



predicted_beds = math.ceil(
    predicted_patients * admission_rate
)



# Emergency staff assumption

# 1 emergency staff handles 50 patients

emergency_staff = math.ceil(
    predicted_patients / 50
)

# Create Report



forecast_report = pd.DataFrame({

    "Resource":[

        "Predicted Patients",

        "Doctors Required Next Day",

        "Beds Required Next Day",

        "Emergency Staff Required"

    ],


    "Forecast_Value":[

        predicted_patients,

        predicted_doctors,

        predicted_beds,

        emergency_staff

    ]

})



# Save report

forecast_report.to_csv(
    "../data/resource_forecast_report.csv",
    index=False
)



print(
    "Resource Forecasting Completed\n"
)


print(
    forecast_report
)