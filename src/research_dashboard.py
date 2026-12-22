import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path
from sklearn.metrics import mean_absolute_error, r2_score

# ==========================================
# 1. PROJECT CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "dataset"
RESULTS_DIR = BASE_DIR / "results"

st.set_page_config(
    page_title="CloudSage Research Dashboard",
    page_icon="☁️",
    layout="wide"
)


# ==========================================
# 2. LOAD DATA
# ==========================================

@st.cache_data
def load_data():
    return pd.read_csv(DATA_DIR / "cloud_servers.csv")


def load_report(filename):
    path = RESULTS_DIR / filename

    if path.exists():
        return pd.read_csv(path)

    return pd.DataFrame()


data = load_data()

waste = load_report("cloud_waste_report.csv")
workload = load_report("workload_report.csv")
placement = load_report("resource_placement_report.csv")
energy = load_report("energy_scheduling_report.csv")
failure = load_report("failure_warning_report.csv")
competition = load_report("resource_competition_report.csv")
performance = load_report("performance_comparison.csv")
predictions = load_report("workload_predictions.csv")


# ==========================================
# 3. DASHBOARD HEADER
# ==========================================

st.title("☁️ CloudSage")

st.subheader(
    "Intelligent Cloud Infrastructure Monitoring, "
    "Workload Analysis and Resource Optimization"
)

st.caption("Research Prototype | Cloud Infrastructure Analysis")

st.divider()


# ==========================================
# 4. SIDEBAR NAVIGATION
# ==========================================

st.sidebar.title("CLOUDSAGE")
st.sidebar.write("Research Navigation")

selected_tab = st.sidebar.radio(
    "Select Research Module",
    [
        "Overview",
        "Cloud Waste Analysis",
        "Workload Analysis",
        "Smart Resource Placement",
        "Energy-Aware Scheduling",
        "Failure Early Warning",
        "Resource Competition",
        "Performance Comparison",
        "ML Workload Prediction"
    ]
)


# ==========================================
# 5. INFRASTRUCTURE OVERVIEW
# ==========================================

if selected_tab == "Overview":

    st.header("Infrastructure Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Servers", len(data))
    col2.metric("Average CPU", f"{data['CPU_Usage'].mean():.1f}%")
    col3.metric("Average Memory", f"{data['Memory_Usage'].mean():.1f}%")
    col4.metric("Average Power", f"{data['Power_Consumption'].mean():.1f} W")

    st.divider()

    st.subheader("Resource Utilization")

    resource_data = data[
        ["Server_ID", "CPU_Usage", "Memory_Usage",
         "Storage_Usage", "Network_Usage"]
    ].melt(
        id_vars="Server_ID",
        var_name="Resource",
        value_name="Usage"
    )

    fig = px.bar(
        resource_data,
        x="Server_ID",
        y="Usage",
        color="Resource",
        barmode="group",
        title="Server Resource Utilization"
    )

    st.plotly_chart(fig, width="stretch")

    st.subheader("Server Information")
    st.dataframe(data, width="stretch")


# ==========================================
# 6. CLOUD WASTE ANALYSIS
# ==========================================

elif selected_tab == "Cloud Waste Analysis":

    st.header("Cloud Waste Intelligence")

    if not waste.empty:

        high_risk = len(
            waste[waste["Waste_Category"] == "High Waste Risk"]
        )

        col1, col2 = st.columns(2)

        col1.metric("High Waste Risk Servers", high_risk)
        col2.metric("Total Servers Analysed", len(waste))

        fig = px.pie(
            waste,
            names="Waste_Category",
            title="Cloud Waste Risk"
        )

        st.plotly_chart(fig, width="stretch")
        st.dataframe(waste, width="stretch")

    else:
        st.warning("Cloud waste report not found.")


# ==========================================
# 7. WORKLOAD ANALYSIS
# ==========================================

elif selected_tab == "Workload Analysis":

    st.header("Workload Behaviour Analysis")

    if not workload.empty:

        fig = px.pie(
            workload,
            names="Workload_Category",
            title="Workload Classification"
        )

        st.plotly_chart(fig, width="stretch")
        st.dataframe(workload, width="stretch")

    else:
        st.warning("Workload report not found.")


# ==========================================
# 8. SMART RESOURCE PLACEMENT
# ==========================================

elif selected_tab == "Smart Resource Placement":

    st.header("Smart Resource Placement")

    if not placement.empty:

        st.success("Resource placement analysis loaded.")
        st.dataframe(placement, width="stretch")

        st.info(
            "The placement algorithm identifies eligible servers "
            "and selects one with lower current resource utilization."
        )

    else:
        st.warning("Placement report not found.")


# ==========================================
# 9. ENERGY-AWARE SCHEDULING
# ==========================================

elif selected_tab == "Energy-Aware Scheduling":

    st.header("Energy-Aware Scheduling")

    if not energy.empty:

        st.dataframe(energy, width="stretch")

        if "Power_Consumption" in energy.columns:

            fig = px.bar(
                energy,
                x="Server_ID",
                y="Power_Consumption",
                title="Reported Server Power Consumption"
            )

            st.plotly_chart(fig, width="stretch")

        st.info(
            "The scheduler selects the eligible server "
            "with the lowest reported power consumption."
        )

    else:
        st.warning("Energy report not found.")


# ==========================================
# 10. FAILURE EARLY WARNING
# ==========================================

elif selected_tab == "Failure Early Warning":

    st.header("Cloud Failure Risk Analysis")

    if not failure.empty:

        high_risk = len(
            failure[failure["Risk_Level"] == "High Risk"]
        )

        moderate_risk = len(
            failure[failure["Risk_Level"] == "Moderate Risk"]
        )

        col1, col2 = st.columns(2)

        col1.metric("High Risk Servers", high_risk)
        col2.metric("Moderate Risk Servers", moderate_risk)

        fig = px.pie(
            failure,
            names="Risk_Level",
            title="Failure Risk Distribution"
        )

        st.plotly_chart(fig, width="stretch")
        st.dataframe(failure, width="stretch")

        st.warning(
            "These are heuristic risk assessments, "
            "not validated predictions of actual failures."
        )

    else:
        st.warning("Failure report not found.")


# ==========================================
# 11. RESOURCE COMPETITION
# ==========================================

elif selected_tab == "Resource Competition":

    st.header("Resource Competition Analyzer")

    if not competition.empty:

        fig = px.pie(
            competition,
            names="Competition_Level",
            title="Resource Competition Distribution"
        )

        st.plotly_chart(fig, width="stretch")
        st.dataframe(competition, width="stretch")

    else:
        st.warning("Competition report not found.")


# ==========================================
# 12. PERFORMANCE COMPARISON
# ==========================================

elif selected_tab == "Performance Comparison":

    st.header("Allocation Strategy Performance")

    if not performance.empty:

        st.dataframe(performance, width="stretch")

        metrics = [
            ("Accepted Workloads", "Accepted Workloads"),
            ("Rejected Workloads", "Rejected Workloads"),
            ("Average Utilization (%)", "Average Resource Utilization"),
            ("Maximum Resource Usage (%)", "Maximum Resource Usage")
        ]

        for column, title in metrics:

            if column in performance.columns:

                fig = px.bar(
                    performance,
                    x="Strategy",
                    y=column,
                    color="Strategy",
                    title=title
                )

                st.plotly_chart(fig, width="stretch")

        st.info(
            "This experiment compares simulated allocation "
            "strategies under identical initial conditions."
        )

    else:
        st.warning("Performance results not found.")


# ==========================================
# 13. ML WORKLOAD PREDICTION
# ==========================================

elif selected_tab == "ML Workload Prediction":

    st.header("Machine Learning Workload Prediction")

    if not predictions.empty:

        actual = predictions["Actual_Next_Hour_CPU"]
        predicted = predictions["Predicted_Next_Hour_CPU"]
        baseline = predictions["Baseline_Prediction"]

        model_mae = mean_absolute_error(actual, predicted)
        baseline_mae = mean_absolute_error(actual, baseline)
        model_r2 = r2_score(actual, predicted)

        col1, col2, col3 = st.columns(3)

        col1.metric("Random Forest MAE", f"{model_mae:.2f}")
        col2.metric("Baseline MAE", f"{baseline_mae:.2f}")
        col3.metric("R² Score", f"{model_r2:.3f}")

        st.divider()

        st.subheader("Actual vs Predicted CPU Usage")

        chart_data = predictions.head(150)

        fig = px.line(
            chart_data,
            x="Hour",
            y=[
                "Actual_Next_Hour_CPU",
                "Predicted_Next_Hour_CPU"
            ],
            title="Actual and Predicted CPU Workload"
        )

        st.plotly_chart(fig, width="stretch")

        st.subheader("Prediction Error Distribution")

        error_data = predictions.copy()

        error_data["Prediction_Error"] = (
            error_data["Actual_Next_Hour_CPU"]
            - error_data["Predicted_Next_Hour_CPU"]
        )

        fig2 = px.histogram(
            error_data,
            x="Prediction_Error",
            title="Distribution of Prediction Errors"
        )

        st.plotly_chart(fig2, width="stretch")

        st.subheader("Model vs Baseline")

        comparison = pd.DataFrame({
            "Method": ["Random Forest", "Baseline"],
            "MAE": [model_mae, baseline_mae]
        })

        fig3 = px.bar(
            comparison,
            x="Method",
            y="MAE",
            color="Method",
            title="Prediction Error Comparison"
        )

        st.plotly_chart(fig3, width="stretch")

        st.subheader("Prediction Results")

        st.dataframe(predictions, width="stretch")

        if model_mae < baseline_mae:
            st.success(
                "Random Forest achieved lower MAE than the baseline "
                "on this test dataset."
            )
        else:
            st.warning(
                "Random Forest did not outperform the baseline. "
                "Further model improvement and evaluation are needed."
            )

        st.info(
            "Research limitation: This model uses simulated cloud data. "
            "Its results do not establish performance on real cloud systems."
        )

    else:
        st.warning(
            "ML prediction results not found. "
            "Run workload_prediction.py first."
        )


# ==========================================
# 14. FOOTER
# ==========================================

st.divider()

st.caption(
    "CloudSage | Cloud Infrastructure Research Prototype"
)

st.caption(
    "Developed using Python, Pandas, Scikit-learn, "
    "Streamlit and Plotly."
)
