import pandas as pd



# Load data

df = pd.read_csv(
    "../data/patient_priority_analysis.csv"
)



recommendations = []


# Critical Patient Analysis


critical_count = (
    df["Priority_Category"]
    .value_counts()
    .get(
        "Critical",
        0
    )
)



if critical_count > 100:

    recommendations.append(
        "Increase ICU beds because critical patients are very high."
    )


elif critical_count > 50:

    recommendations.append(
        "Monitor ICU capacity and keep emergency beds available."
    )


else:

    recommendations.append(
        "Current critical patient load is manageable."
    )


# Waiting Time Analysis

avg_waiting = (
    df["Waiting_Time"]
    .mean()
)



if avg_waiting > 60:

    recommendations.append(
        "Reduce waiting time by increasing medical staff."
    )


else:

    recommendations.append(
        "Waiting time is under control."
    )

# Doctor Recommendation


peak_hour = (
    pd.to_datetime(
        df["Arrival_Time"],
        format="%H:%M"
    )
    .dt.hour
    .value_counts()
    .idxmax()
)



recommendations.append(
    f"Increase doctors during peak hour {peak_hour}:00."
)

# Oxygen Analysis


low_oxygen = (
    (df["Oxygen_Level"] < 90)
    .sum()
)



if low_oxygen > 50:

    recommendations.append(
        "Keep additional oxygen support units ready."
    )


else:

    recommendations.append(
        "Oxygen related emergencies are within normal range."
    )

# Admission Analysis


admission_cases = (
    df["Treatment_Required"]
    .value_counts()
    .get(
        "Yes",
        0
    )
)



if admission_cases > len(df)*0.3:

    recommendations.append(
        "Increase bed availability due to high admission demand."
    )


else:

    recommendations.append(
        "Current bed capacity appears sufficient."
    )



# Extra recommendations

recommendations.extend([

    "Use patient priority score for faster emergency decisions.",

    "Analyze hourly arrivals regularly for resource planning.",

    "Maintain emergency staff during high patient load periods.",

    "Review waiting queues frequently.",

    "Use analytics dashboard for hospital monitoring."

])



# Create report


recommendation_report = pd.DataFrame({

    "Recommendation_ID":
    range(
        1,
        len(recommendations)+1
    ),


    "AI_Recommendation":
    recommendations

})



# Save file


recommendation_report.to_csv(
    "../data/ai_recommendations.csv",
    index=False
)



print(
    "AI Recommendation System Completed\n"
)


print(
    recommendation_report
)