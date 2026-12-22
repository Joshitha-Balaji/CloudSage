import pandas as pd
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load server dataset
data = pd.read_csv(
    BASE_DIR / "dataset" / "cloud_servers.csv"
)

print("=" * 55)
print("       CLOUDSAGE - ENERGY AWARE SCHEDULER")
print("=" * 55)

# Incoming workload requirements
required_cpu = 10
required_memory = 10
required_storage = 10

print("\n1. INCOMING WORKLOAD")
print("CPU Required:", required_cpu, "%")
print("Memory Required:", required_memory, "%")
print("Storage Required:", required_storage, "%")

# Calculate available resources
data["Available_CPU"] = 100 - data["CPU_Usage"]
data["Available_Memory"] = 100 - data["Memory_Usage"]
data["Available_Storage"] = 100 - data["Storage_Usage"]

# Find suitable servers
eligible = data[
    (data["Available_CPU"] >= required_cpu) &
    (data["Available_Memory"] >= required_memory) &
    (data["Available_Storage"] >= required_storage)
].copy()

print("\n2. ENERGY-AWARE SERVER SELECTION")

if eligible.empty:

    print("No suitable server is available.")

else:

    # Select eligible server with lowest reported power
    eligible = eligible.sort_values(
        by="Power_Consumption"
    )

    selected = eligible.iloc[0]

    print("Selected Server:", selected["Server_ID"])

    print(
        "Reported Power Consumption:",
        selected["Power_Consumption"], "W"
    )

    print("\n3. RESOURCE STATUS AFTER PLACEMENT")

    print(
        "CPU:",
        selected["CPU_Usage"] + required_cpu, "%"
    )

    print(
        "Memory:",
        selected["Memory_Usage"] + required_memory, "%"
    )

    print(
        "Storage:",
        selected["Storage_Usage"] + required_storage, "%"
    )

    print("\n4. SCHEDULING DECISION")

    print(
        "Workload assigned to",
        selected["Server_ID"],
        "based on the lowest reported power among eligible servers."
    )

# Save report
results_dir = BASE_DIR / "results"
results_dir.mkdir(exist_ok=True)

eligible.to_csv(
    results_dir / "energy_scheduling_report.csv",
    index=False
)

print("\nReport saved successfully!")

print("\n" + "=" * 55)
print("       ENERGY SCHEDULING COMPLETED")
print("=" * 55)
