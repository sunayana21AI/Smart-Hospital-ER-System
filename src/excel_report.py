import pandas as pd


# Load all reports


patient_data = pd.read_csv(
    "../data/patient_record.csv"
)



priority_data = pd.read_csv(
    "../data/patient_priority_analysis.csv"
)



doctor_data = pd.read_csv(
    "../data/doctor_requirement_report.csv"
)



bed_data = pd.read_csv(
    "../data/bed_occupancy_report.csv"
)



kpi_data = pd.read_csv(
    "../data/hospital_kpi_report.csv"
)



# Create Excel file


with pd.ExcelWriter(
    "../hospital_analytics_report.xlsx",
    engine="openpyxl"
) as writer:


    patient_data.to_excel(

        writer,

        sheet_name="Patient Records",

        index=False

    )



    priority_data.to_excel(

        writer,

        sheet_name="Priority Analysis",

        index=False

    )



    doctor_data.to_excel(

        writer,

        sheet_name="Doctor Requirement",

        index=False

    )



    bed_data.to_excel(

        writer,

        sheet_name="Bed Occupancy",

        index=False

    )



    kpi_data.to_excel(

        writer,

        sheet_name="Summary Dashboard",

        index=False

    )



print(
    "Excel Report Generated Successfully!"
)