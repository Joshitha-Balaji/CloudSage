import streamlit as st
import pandas as pd
import plotly.express as px

from pathlib import Path
from sklearn.metrics import mean_absolute_error, r2_score

BASE_DIR = Path(__file__).resolve().parent.parent

file_path = BASE_DIR / "results" / "workload_predictions.csv"

st.set_page_config(
    page_title="CloudSage ML Dashboard",
    page_icon="☁️",
    layout="wide"
)

st.title("CloudSage - ML Workload Prediction")
st.write("Machine Learning-Based Cloud CPU Workload Analysis")

df = pd.read_csv(file_path)

actual = df["Actual_Next_Hour_CPU"]
predicted = df["Predicted_Next_Hour_CPU"]
baseline = df["Baseline_Prediction"]

mae = mean_absolute_error(actual, predicted)
baseline_mae = mean_absolute_error(actual, baseline)
r2 = r2_score(actual, predicted)

st.subheader("Model Performance")

col1, col2, col3 = st.columns(3)

col1.metric("Model MAE", round(mae, 2))
col2.metric("Baseline MAE", round(baseline_mae, 2))
col3.metric("R² Score", round(r2, 3))

st.divider()

st.subheader("Actual vs Predicted CPU Usage")

chart_data = df.head(150)

fig = px.line(
    chart_data,
    x="Hour",
    y=["Actual_Next_Hour_CPU", "Predicted_Next_Hour_CPU"],
    color_discrete_sequence=["blue", "orange"],
    title="CPU Workload Prediction"
)

st.plotly_chart(fig, width="stretch")

st.subheader("Prediction Error")

df["Prediction_Error"] = actual - predicted

error_chart = px.histogram(
    df,
    x="Prediction_Error",
    title="Distribution of Prediction Errors"
)

st.plotly_chart(error_chart, width="stretch")

st.subheader("Baseline Comparison")

comparison = pd.DataFrame({
    "Method": ["Random Forest", "Baseline"],
    "MAE": [mae, baseline_mae]
})

fig2 = px.bar(
    comparison,
    x="Method",
    y="MAE",
    title="Prediction Accuracy Comparison"
)

st.plotly_chart(fig2, width="stretch")

st.subheader("Prediction Results")

st.dataframe(df, width="stretch")

st.caption(
    "Research prototype using simulated cloud workload data."
)