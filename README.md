# ☁️ CloudSage
### Intelligent Cloud Infrastructure Monitoring, Workload Prediction and Resource Optimization

CloudSage is a Python-based cloud infrastructure research prototype designed to analyse server resource utilization, identify potential resource wastage, study workload behaviour and explore resource optimization strategies.

The project combines infrastructure monitoring, heuristic analysis, simulated scheduling experiments and machine learning-based CPU workload prediction through an interactive dashboard.

## 🎯 Research Objective

To investigate how resource utilization analysis and workload prediction can support more efficient cloud infrastructure resource management.

## 🚀 Key Features

1. **Infrastructure Monitoring** – Analyses CPU, memory, storage and network utilization.
2. **Cloud Waste Analysis** – Identifies potentially underutilized servers.
3. **Workload Behaviour Analysis** – Classifies workloads based on resource usage.
4. **Smart Resource Placement** – Simulates workload placement across eligible servers.
5. **Energy-Aware Scheduling** – Explores scheduling using reported power values.
6. **Failure Early Warning** – Identifies potential resource-related risk conditions.
7. **Resource Competition Analysis** – Detects simultaneous high resource utilization.
8. **Performance Comparison** – Compares simulated resource allocation strategies.
9. **ML Workload Prediction** – Uses Random Forest regression to estimate next-hour CPU utilization.

## 🧠 Machine Learning

CloudSage uses a Random Forest Regression model to predict next-hour CPU utilization.

Input features:
- Current CPU utilization
- Memory utilization
- Storage utilization
- Network utilization
- Hour of observation

Evaluation metrics:
- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- R² Score

The model is also compared against a persistence baseline.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Plotly
- Matplotlib
- Git and GitHub

## 📁 Project Structure

```text
CloudSage/
│
├── dataset/
│   ├── cloud_servers.csv
│   └── historical_cloud_data.csv
│
├── src/
│   ├── main.py
│   ├── dashboard.py
│   ├── cloud_waste.py
│   ├── workload_analyzer.py
│   ├── smart_resource_placement.py
│   ├── energy_scheduler.py
│   ├── failure_early_warning.py
│   ├── resource_competition.py
│   ├── performance_comparison.py
│   ├── generate_dataset.py
│   ├── workload_prediction.py
│   └── research_dashboard.py
│
├── results/
│
├── .streamlit/
└── README.md
```

## ⚙️ Installation and Execution

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Enter the project directory

```bash
cd CloudSage
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

Windows Git Bash:

```bash
source .venv/Scripts/activate
```

### 5. Install dependencies

```bash
python -m pip install pandas numpy scikit-learn matplotlib streamlit plotly
```

### 6. Generate the historical dataset

```bash
python src/generate_dataset.py
```

### 7. Generate workload predictions

```bash
python src/workload_prediction.py
```

### 8. Launch the research dashboard

```bash
python -m streamlit run src/research_dashboard.py
```

Open `http://localhost:8501` in your browser.

## 🔬 Research Methodology

The prototype follows these stages:

1. Collect and prepare server resource utilization data.
2. Analyse resource utilization patterns.
3. Identify potential underutilization and overload conditions.
4. Simulate resource placement and scheduling decisions.
5. Compare allocation strategies using experimental workloads.
6. Train a machine learning model for next-hour CPU utilization estimation.
7. Evaluate prediction performance using standard regression metrics.

## ⚠️ Research Limitations

- The historical workload dataset is synthetically generated.
- Scheduling and placement decisions are simulated rather than deployed on a real cloud platform.
- Energy values are illustrative and are not measured power consumption.
- Failure warnings are heuristic assessments, not validated failure predictions.
- Machine learning results require validation using real-world cloud workload traces.

## 🔮 Future Scope

- Integration with real cloud infrastructure.
- Evaluation using publicly available cloud workload traces.
- Advanced workload forecasting.
- Improved resource allocation algorithms.
- More realistic energy-efficiency evaluation.
- Cloud platform integration.

## 👩‍💻 Project Status

Research prototype – initial implementation and experimental evaluation.

Developed as an independent computer science and cloud infrastructure research project.
```

**Important:** Replace `YOUR_GITHUB_REPOSITORY_URL` with your actual repository URL before publishing.

### Next
Save the file. Then we'll upload the finalized README and project updates to GitHub.