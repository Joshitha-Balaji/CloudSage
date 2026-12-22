import pandas as pd
import numpy as np
from pathlib import Path

np.random.seed(42)

records = []

servers = [f"Server_{i:02d}" for i in range(1, 11)]

for server in servers:
    base_cpu = np.random.randint(20, 60)
    base_memory = np.random.randint(25, 65)

    for hour in range(720):

        cpu = base_cpu + np.random.normal(0, 12)
        memory = base_memory + np.random.normal(0, 10)

        # Simulate daily workload variation
        daily_pattern = 15 * np.sin(2 * np.pi * (hour % 24) / 24)

        cpu += daily_pattern

        cpu = np.clip(cpu, 5, 100)
        memory = np.clip(memory, 5, 100)

        storage = np.clip(
            np.random.normal(55, 15), 5, 100
        )

        network = np.clip(
            np.random.normal(cpu * 0.7, 12), 5, 100
        )

        records.append({
            "Server_ID": server,
            "Hour": hour,
            "CPU_Usage": round(cpu, 2),
            "Memory_Usage": round(memory, 2),
            "Storage_Usage": round(storage, 2),
            "Network_Usage": round(network, 2)
        })

df = pd.DataFrame(records)

output = Path(__file__).resolve().parent.parent / "dataset"
output.mkdir(exist_ok=True)

df.to_csv(output / "historical_cloud_data.csv", index=False)

print("Historical dataset created successfully!")
print("Total records:", len(df))
print(df.head())