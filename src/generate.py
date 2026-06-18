import pandas as pd
from faker import Faker
import random

fake = Faker()
patients = []

for i in range (1,1501):
    patient = {

        "Patient_ID": f"P{i:04d}",

        "Age": random.randint(1,90),

        "Gender": random.choice(
            ["Male","Female"]
        ),

        "Arrival_Time": fake.time(
            pattern="%H:%M"
        ),

        "Heart_Rate": random.randint(
            20,300
        ),

        "Oxygen_Level": random.randint(
            45,120
        ),

        "Temperature": round(
            random.uniform(97,103),
            1
        ),

        "Blood_Pressure":
        f"{random.randint(60,150)}/{random.randint(40,100)}",


        "Severity_Score": random.randint(
            1,10
        ),


        "Waiting_Time": random.randint(
            5,180
        ),


        "Treatment_Required":
        random.choice(
            ["Yes","No"]
        )
    }


    patients.append(patient) 


df = pd.DataFrame(patients)

df.to_csv("../data/patient_record.csv", index=False)

print (df.head())

print("Data successfully added!")