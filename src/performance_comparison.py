import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

data = pd.read_csv(
    BASE_DIR / "dataset" / "cloud_servers.csv"
)

print("=" * 60)
print("       CLOUDSAGE - ALLOCATION EXPERIMENT")
print("=" * 60)

# Simulated incoming workloads
workloads = [
    {"CPU": 10, "Memory": 15, "Storage": 10},
    {"CPU": 20, "Memory": 10, "Storage": 15},
    {"CPU": 15, "Memory": 20, "Storage": 10},
    {"CPU": 25, "Memory": 15, "Storage": 10},
    {"CPU": 10, "Memory": 10, "Storage": 20},
    {"CPU": 15, "Memory": 15, "Storage": 15},
    {"CPU": 20, "Memory": 20, "Storage": 10},
    {"CPU": 10, "Memory": 15, "Storage": 20}
]

resources = ["CPU", "Memory", "Storage"]


# Allocation simulation
def run_experiment(strategy):

    servers = data.copy().reset_index(drop=True)

    accepted = 0
    rejected = 0
    next_server = 0

    for workload in workloads:

        eligible = []

        for index, server in servers.iterrows():

            fits = all(
                server[f"{resource}_Usage"] +
                workload[resource] <= 100
                for resource in resources
            )

            if fits:
                eligible.append(index)

        if not eligible:

            rejected += 1
            continue

        if strategy == "Baseline":

            selected = next(
                (
                    index for index in eligible
                    if index >= next_server
                ),
                eligible[0]
            )

            next_server = (selected + 1) % len(servers)

        else:

            # Select the server with the lowest
            # projected maximum resource utilization

            def projected_score(index):

                server = servers.loc[index]

                projected = [
                    server[f"{resource}_Usage"] +
                    workload[resource]
                    for resource in resources
                ]

                return max(projected)

            selected = min(
                eligible,
                key=projected_score
            )

        # Allocate workload
        for resource in resources:

            servers.loc[
                selected,
                f"{resource}_Usage"
            ] += workload[resource]

        accepted += 1

    # Calculate final metrics
    average_utilization = servers[
        [f"{r}_Usage" for r in resources]
    ].mean().mean()

    maximum_utilization = servers[
        [f"{r}_Usage" for r in resources]
    ].max().max()

    return {
        "Strategy": strategy,
        "Accepted Workloads": accepted,
        "Rejected Workloads": rejected,
        "Average Utilization (%)": round(
            average_utilization, 2
        ),
        "Maximum Resource Usage (%)": round(
            maximum_utilization, 2
        )
    }


# Run both strategies
baseline = run_experiment("Baseline")

resource_aware = run_experiment("Resource Aware")

comparison = pd.DataFrame([
    baseline,
    resource_aware
])

print("\nALLOCATION EXPERIMENT RESULTS")

print(comparison.to_string(index=False))

# Save experiment
results_dir = BASE_DIR / "results"
results_dir.mkdir(exist_ok=True)

comparison.to_csv(
    results_dir / "performance_comparison.csv",
    index=False
)

print("\nExperiment report saved successfully!")

print("\n" + "=" * 60)
print("       EXPERIMENT COMPLETED")
print("=" * 60)