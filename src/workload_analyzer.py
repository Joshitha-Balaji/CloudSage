import pandas as pd
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load dataset
data = pd.read_csv(
    BASE_DIR / "dataset" / "cloud_servers.csv"
)

print("=" * 55)
print("       CLOUDSAGE - WORKLOAD BEHAVIOUR ANALYZER")
print("=" * 55)

# Calculate average workload
data["Workload_Score"] = data[
    ["CPU_Usage", "Memory_Usage", "Network_Usage"]
].mean(axis=1)

# Classify workload
def classify_workload(score):

    if score >= 75:
        return "Heavy Workload"

    elif score >= 40:
        return "Moderate Workload"

    else:
        return "Light Workload"


data["Workload_Category"] = data["Workload_Score"].apply(
    classify_workload
)

# Display analysis
print("\n1. WORKLOAD CLASSIFICATION")

print(
    data[
        [
            "Server_ID",
            "Workload_Score",
            "Workload_Category"
        ]
    ].to_string(index=False)
)

# Count workload categories
print("\n2. WORKLOAD DISTRIBUTION")

print(
    data["Workload_Category"].value_counts().to_string()
)

# Identify heavy workloads
heavy = data[
    data["Workload_Category"] == "Heavy Workload"
]

print("\n3. HEAVY WORKLOAD SERVERS")

if not heavy.empty:

    print(heavy["Server_ID"].to_list())

else:

    print("No heavy workloads detected.")

# Recommendations
print("\n4. WORKLOAD RECOMMENDATIONS")

for _, row in data.iterrows():

    if row["Workload_Category"] == "Heavy Workload":

        print(row["Server_ID"], "- Monitor capacity and workload distribution.")

    elif row["Workload_Category"] == "Light Workload":

        print(row["Server_ID"], "- Review for possible workload consolidation.")

    else:

        print(row["Server_ID"], "- Continue monitoring.")

# Save results
results_dir = BASE_DIR / "results"
results_dir.mkdir(exist_ok=True)

output_file = results_dir / "workload_report.csv"

data.to_csv(output_file, index=False)

print("\nReport saved:", output_file)

print("\n" + "=" * 55)
print("       WORKLOAD ANALYSIS COMPLETED")
print("=" * 55)