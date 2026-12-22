import pandas as pd
import numpy as np

# Load dataset
data = pd.read_csv("dataset/cloud_servers.csv")

print("=" * 50)
print("       CLOUDSAGE INTELLIGENCE SYSTEM")
print("=" * 50)

# 1. Server Monitoring
print("\n1. CLOUD SERVER MONITORING")
print(data.to_string(index=False))

# 2. CPU Monitoring
print("\n2. CPU MONITORING")
print("Average CPU:", round(data["CPU_Usage"].mean(), 2), "%")
print("Highest CPU:", data.loc[data["CPU_Usage"].idxmax(), "Server_ID"])
print("Lowest CPU:", data.loc[data["CPU_Usage"].idxmin(), "Server_ID"])

# 3. Memory Monitoring
print("\n3. MEMORY MONITORING")
print("Average Memory:", round(data["Memory_Usage"].mean(), 2), "%")

# 4. Storage Analysis
print("\n4. STORAGE ANALYSIS")
print("Average Storage:", round(data["Storage_Usage"].mean(), 2), "%")

# 5. Network Monitoring
print("\n5. NETWORK MONITORING")
print("Average Network:", round(data["Network_Usage"].mean(), 2), "%")

# 6. Overload Detection
print("\n6. OVERLOAD DETECTION")
overloaded = data[
    (data["CPU_Usage"] >= 80) |
    (data["Memory_Usage"] >= 85)
]

if len(overloaded) > 0:
    print(overloaded[["Server_ID", "CPU_Usage", "Memory_Usage"]].to_string(index=False))
else:
    print("No overloaded servers.")

# 7. Underutilization Detection
print("\n7. UNDERUTILIZATION DETECTION")
underused = data[
    (data["CPU_Usage"] <= 25) &
    (data["Memory_Usage"] <= 30)
]

if len(underused) > 0:
    print(underused[["Server_ID", "CPU_Usage", "Memory_Usage"]].to_string(index=False))
else:
    print("No underutilized servers.")

# 8. Resource Optimization
print("\n8. RESOURCE OPTIMIZATION")

for _, row in data.iterrows():
    if row["CPU_Usage"] >= 80:
        print(row["Server_ID"], ": Consider redistributing workloads.")
    elif row["CPU_Usage"] <= 25:
        print(row["Server_ID"], ": Consider consolidating workloads.")
    else:
        print(row["Server_ID"], ": Resource usage is moderate.")

# 9. Power Consumption
print("\n9. POWER CONSUMPTION")
print("Total Power:", data["Power_Consumption"].sum(), "Watts")
print("Average Power:", round(data["Power_Consumption"].mean(), 2), "Watts")

# 10. Cloud Waste Detection
print("\n10. CLOUD WASTE DETECTION")
waste = data[
    (data["CPU_Usage"] < 30) &
    (data["Memory_Usage"] < 35)
]

if len(waste) > 0:
    print("Potential waste:", waste["Server_ID"].to_list())
else:
    print("No potential waste detected.")

# 11. Workload Behaviour
print("\n11. WORKLOAD BEHAVIOUR ANALYSIS")
data["Average_Load"] = data[
    ["CPU_Usage", "Memory_Usage", "Network_Usage"]
].mean(axis=1)

for _, row in data.iterrows():
    if row["Average_Load"] >= 80:
        print(row["Server_ID"], ": Heavy workload")
    elif row["Average_Load"] <= 30:
        print(row["Server_ID"], ": Light workload")
    else:
        print(row["Server_ID"], ": Normal workload")

# 12. Failure Warning
print("\n12. CLOUD FAILURE EARLY WARNING")
warnings = data[
    (data["CPU_Usage"] >= 95) |
    (data["Memory_Usage"] >= 95) |
    (data["Storage_Usage"] >= 95)
]

if len(warnings) > 0:
    print("Warning: Check these servers:", warnings["Server_ID"].to_list())
else:
    print("No critical resource usage detected.")

# 13. Resource Competition
print("\n13. RESOURCE COMPETITION ANALYSIS")
competition = data[
    (data["CPU_Usage"] > 80) &
    (data["Memory_Usage"] > 80)
]

if len(competition) > 0:
    print("High resource competition:", competition["Server_ID"].to_list())
else:
    print("No major resource competition detected.")

# Final Summary
print("\n" + "=" * 50)
print("       CLOUDSAGE ANALYSIS COMPLETED")
print("=" * 50)