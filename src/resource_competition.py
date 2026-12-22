import pandas as pd
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load dataset
data = pd.read_csv(
    BASE_DIR / "dataset" / "cloud_servers.csv"
)

print("=" * 55)
print("    CLOUDSAGE - RESOURCE COMPETITION ANALYZER")
print("=" * 55)

# Count heavily utilized resources
def analyze_competition(row):

    resources = {
        "CPU": row["CPU_Usage"],
        "Memory": row["Memory_Usage"],
        "Storage": row["Storage_Usage"],
        "Network": row["Network_Usage"]
    }

    high_resources = [
        name for name, usage in resources.items()
        if usage >= 75
    ]

    return len(high_resources)


data["Competition_Count"] = data.apply(
    analyze_competition,
    axis=1
)

# Classify competition risk
def classify_competition(count):

    if count >= 3:
        return "High Competition"

    elif count == 2:
        return "Moderate Competition"

    else:
        return "Low Competition"


data["Competition_Level"] = data["Competition_Count"].apply(
    classify_competition
)

# Display analysis
print("\n1. RESOURCE COMPETITION ANALYSIS")

print(
    data[
        [
            "Server_ID",
            "CPU_Usage",
            "Memory_Usage",
            "Storage_Usage",
            "Network_Usage",
            "Competition_Count",
            "Competition_Level"
        ]
    ].to_string(index=False)
)

# Identify high competition servers
print("\n2. HIGH COMPETITION SERVERS")

high_competition = data[
    data["Competition_Level"] == "High Competition"
]

if not high_competition.empty:

    print(high_competition["Server_ID"].to_list())

else:

    print("No high competition servers detected.")

# Recommendations
print("\n3. RESOURCE MANAGEMENT RECOMMENDATIONS")

for _, row in data.iterrows():

    if row["Competition_Level"] == "High Competition":

        print(row["Server_ID"], "- Review workload distribution.")

    elif row["Competition_Level"] == "Moderate Competition":

        print(row["Server_ID"], "- Monitor resource utilization.")

    else:

        print(row["Server_ID"], "- No major utilization warning.")

# Save report
results_dir = BASE_DIR / "results"
results_dir.mkdir(exist_ok=True)

output_file = results_dir / "resource_competition_report.csv"

data.to_csv(output_file, index=False)

print("\nReport saved:", output_file)

print("\n" + "=" * 55)
print("    RESOURCE COMPETITION ANALYSIS COMPLETED")
print("=" * 55)