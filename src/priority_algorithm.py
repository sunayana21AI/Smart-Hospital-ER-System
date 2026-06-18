import pandas as pd

df = pd.read_csv(
    "../data/patient_record.csv"
)

def calculate_priority(row):

    score = 0


    if row["Oxygen_Level"] < 90:
        score += 30


    if row["Heart_Rate"] > 120:
        score += 20


    if row["Temperature"] > 102:
        score += 15


    if row["Age"] > 65:
        score += 10


    score += row["Severity_Score"] * 5


    return score


df["Priority_Score"] = df.apply(
    calculate_priority,
    axis=1
)

def classify_patient(score):

    if score <= 25:
        return "Normal"

    elif score <= 50:
        return "Moderate"

    elif score <= 75:
        return "High Priority"

    else:
        return "Critical"



df["Priority_Category"] = df[
    "Priority_Score"
].apply(classify_patient)


df.to_csv(
    "../data/patient_priority_analysis.csv",
    index=False
)

print("Priority calculation completed!")

print(
    df[
        [
        "Patient_ID",
        "Priority_Score",
        "Priority_Category"
        ]
    ].head()
)