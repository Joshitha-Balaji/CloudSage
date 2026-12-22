import pandas as pd
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load dataset
data = pd.read_csv(
    BASE_DIR / "dataset" / "cloud_servers.csv"
)

print("=" * 55)
print("       CLOUDSAGE - FAILURE EARLY WARNING")
print("=" * 55)

# Calculate risk score
def calculate_risk(row):

    score = 0

    if row["CPU_Usage"] >= 90:
        score += 35
    elif row["CPU_Usage"] >= 75:
        score += 20

    if row["Memory_Usage"] >= 90:
        score += 35
    elif row["Memory_Usage"] >= 75:
        score += 20

    if row["Storage_Usage"] >= 90:
        score += 30
    elif row["Storage_Usage"] >= 75:
        score += 15

    return score


data["Failure_Risk_Score"] = data.apply(
    calculate_risk,
    axis=1
)

# Classify risk
def classify_risk(score):

    if score >= 70:
        return "High Risk"

    elif score >= 35:
        return "Moderate Risk"

    else:
        return "Low Risk"


data["Risk_Level"] = data["Failure_Risk_Score"].apply(
    classify_risk
)

# Display results
print("\n1. SERVER RISK ANALYSIS")

print(
    data[
        [
            "Server_ID",
            "CPU_Usage",
            "Memory_Usage",
            "Storage_Usage",
            "Failure_Risk_Score",
            "Risk_Level"
        ]
    ].to_string(index=False)
)

# Identify high-risk servers
print("\n2. HIGH RISK SERVERS")

high_risk = data[
    data["Risk_Level"] == "High Risk"
]

if not high_risk.empty:

    for server in high_risk["Server_ID"]:
        print(server, "- Immediate investigation recommended.")

else:

    print("No high-risk servers detected.")

# Recommendations
print("\n3. PREVENTIVE RECOMMENDATIONS")

for _, row in data.iterrows():

    if row["Risk_Level"] == "High Risk":
        print(row["Server_ID"], "- Investigate resource saturation.")

    elif row["Risk_Level"] == "Moderate Risk":
        print(row["Server_ID"], "- Monitor resource usage closely.")

    else:
        print(row["Server_ID"], "- Resource levels appear normal.")

# Save report
results_dir = BASE_DIR / "results"
results_dir.mkdir(exist_ok=True)

output_file = results_dir / "failure_warning_report.csv"

data.to_csv(output_file, index=False)

print("\nReport saved:", output_file)

print("\n" + "=" * 55)
print("       FAILURE WARNING ANALYSIS COMPLETED")
print("=" * 55)