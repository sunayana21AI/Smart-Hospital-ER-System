import pandas as pd

df = pd.read_csv("../data/patient_priority_analysis.csv")

category_count = (df["Priority_Category"].value_counts())

avg_waiting = (df.groupby ("Priority_Category")["Waiting_Time"].mean().round(2))

queue_report = pd.DataFrame({"Patient_Category":category_count.index,"Number_of_Patients":category_count.values})

queue_report["Average_Waiting_Time"] = (queue_report["Patient_Category"].map(avg_waiting))

queue_report.to_csv("../data/queue_analysis_report.csv",index=False)

print("Queue Analysis Completed\n")

print(queue_report)
