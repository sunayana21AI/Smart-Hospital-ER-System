import pandas as pd

df = pd.read_csv("../data/patient_record.csv")

print("Dataset Loaded")
print(df.head())

report = {}

invalid_age = df[
    (df["Age"] < 0)
]

report["Invalid Age Count"] = len(invalid_age)

invalid_oxygen = df[
    (df["Oxygen_Level"] < 0) |
    (df["Oxygen_Level"] > 100)
]

report["Invalid Oxygen Count"] = len(invalid_oxygen)

invalid_heart = df[
    (df["Heart_Rate"] < 20) |
    (df["Heart_Rate"] > 250)
]

report["Invalid Heart Rate Count"] = len(invalid_heart)

missing_values = df.isnull().sum()

report["Total Missing Values"] = (
    missing_values.sum()
)

print("\nValidation Report")

for key,value in report.items():

    print(
        key,
        ":",
        value
    )


validation_df = pd.DataFrame(
    report.items(),
    columns=[
        "Validation Check",
        "Count"
    ]
)

validation_df.to_csv(
    "../data/validation_report.csv",
    index=False
)

print("\nValidation report created successfully")