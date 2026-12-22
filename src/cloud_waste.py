import pandas as pd
from pathlib import Path

# Load cloud server dataset
BASE_DIR = Path(__file__).resolve().parent.parent
data = pd.read_csv(BASE_DIR / "dataset" / "cloud_servers.csv")

print("=" * 55)
print("       CLOUDSAGE - CLOUD WASTE INTELLIGENCE")
print("=" * 55)

# Calculate average resource utilization
data["Average_Utilization"] = data[
    ["CPU_Usage", "Memory_Usage", "Storage_Usage"]
].mean(axis=1)

# Calculate waste risk score
def calculate_waste_score(row):

    score = 0

    if row["CPU_Usage"] < 30:
        score += 40

    if row["Memory_Usage"] < 35:
        score += 35

    if row["Storage_Usage"] < 40:
        score += 25

    return score


data["Waste_Risk_Score"] = data.apply(
    calculate_waste_score,
    axis=1
)

# Classify servers
def classify_server(score):

    if score >= 75:
        return "High Waste Risk"

    elif score >= 40:
        return "Moderate Waste Risk"

    else:
        return "Low Waste Risk"


data["Waste_Category"] = data["Waste_Risk_Score"].apply(
    classify_server
)

# Display results
print("\n1. SERVER WASTE RISK ANALYSIS")

print(
    data[
        [
            "Server_ID",
            "Average_Utilization",
            "Waste_Risk_Score",
            "Waste_Category"
        ]
    ].to_string(index=False)
)

# Identify high-risk servers
high_risk = data[
    data["Waste_Category"] == "High Waste Risk"
]

print("\n2. HIGH WASTE RISK SERVERS")

if not high_risk.empty:

    for server in high_risk["Server_ID"]:
        print(server, "- Review for possible consolidation.")

else:

    print("No high-risk servers detected.")

# Resource consolidation recommendations
print("\n3. RESOURCE CONSOLIDATION RECOMMENDATIONS")

for _, row in data.iterrows():

    if row["Waste_Risk_Score"] >= 75:

        print(
            row["Server_ID"],
            "- Candidate for workload consolidation review."
        )

    elif row["Waste_Risk_Score"] >= 40:

        print(
            row["Server_ID"],
            "- Monitor resource usage."
        )

    else:

        print(
            row["Server_ID"],
            "- Resource utilization appears acceptable."
        )

# Summary
print("\n4. CLOUD WASTE SUMMARY")

print("Total Servers:", len(data))

print("High Risk Servers:", len(high_risk))

print(
    "Average Resource Utilization:",
    round(data["Average_Utilization"].mean(), 2),
    "%"
)

# Save results
results_dir = BASE_DIR / "results"
results_dir.mkdir(exist_ok=True)

output_file = results_dir / "cloud_waste_report.csv"

data.to_csv(output_file, index=False)

print("\nReport saved successfully!")
print(output_file)

print("\n" + "=" * 55)
print("       CLOUD WASTE ANALYSIS COMPLETED")
print("=" * 55)