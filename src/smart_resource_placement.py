import pandas as pd
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load server dataset
data = pd.read_csv(
    BASE_DIR / "dataset" / "cloud_servers.csv"
)

print("=" * 55)
print("       CLOUDSAGE - SMART RESOURCE PLACEMENT")
print("=" * 55)

# Simulated incoming workload requirements
required_cpu = 15
required_memory = 20
required_storage = 10

# Calculate resource availability
data["Available_CPU"] = 100 - data["CPU_Usage"]
data["Available_Memory"] = 100 - data["Memory_Usage"]
data["Available_Storage"] = 100 - data["Storage_Usage"]

# Check placement eligibility
eligible = data[
    (data["Available_CPU"] >= required_cpu) &
    (data["Available_Memory"] >= required_memory) &
    (data["Available_Storage"] >= required_storage)
].copy()

print("\n1. INCOMING WORKLOAD REQUIREMENTS")

print("CPU:", required_cpu, "%")
print("Memory:", required_memory, "%")
print("Storage:", required_storage, "%")

print("\n2. ELIGIBLE SERVERS")

if eligible.empty:

    print("No suitable server found.")

else:

    # Calculate average current utilization
    eligible["Utilization_Score"] = eligible[
        ["CPU_Usage", "Memory_Usage", "Storage_Usage"]
    ].mean(axis=1)

    # Select the least utilized eligible server
    eligible = eligible.sort_values(
        by="Utilization_Score"
    )

    print(
        eligible[
            [
                "Server_ID",
                "Available_CPU",
                "Available_Memory",
                "Available_Storage"
            ]
        ].to_string(index=False)
    )

    selected = eligible.iloc[0]

    print("\n3. SMART PLACEMENT DECISION")

    print("Selected Server:", selected["Server_ID"])

    print("\n4. RESOURCE UTILIZATION AFTER PLACEMENT")

    print(
        "CPU:",
        selected["CPU_Usage"] + required_cpu,
        "%"
    )

    print(
        "Memory:",
        selected["Memory_Usage"] + required_memory,
        "%"
    )

    print(
        "Storage:",
        selected["Storage_Usage"] + required_storage,
        "%"
    )

# Save eligible server report
results_dir = BASE_DIR / "results"
results_dir.mkdir(exist_ok=True)

eligible.to_csv(
    results_dir / "resource_placement_report.csv",
    index=False
)

print("\nReport saved successfully!")

print("\n" + "=" * 55)
print("       RESOURCE PLACEMENT COMPLETED")
print("=" * 55)