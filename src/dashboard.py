import streamlit as st
import pandas as pd
import plotly.express as px

# PAGE CONFIGURATION
st.set_page_config(
    page_title="CloudSage",
    page_icon="☁️",
    layout="wide"
)

# LOAD DATASET
data = pd.read_csv("dataset/cloud_servers.csv")

# DASHBOARD HEADER
st.title("☁️ CloudSage")
st.subheader(
    "Intelligent Cloud Infrastructure Monitoring System"
)

st.markdown("---")

# KEY PERFORMANCE INDICATORS
st.header("📊 Infrastructure Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Servers",
    len(data)
)

col2.metric(
    "Average CPU Usage",
    f"{data['CPU_Usage'].mean():.1f}%"
)

col3.metric(
    "Average Memory",
    f"{data['Memory_Usage'].mean():.1f}%"
)

col4.metric(
    "Total Power",
    f"{data['Power_Consumption'].sum()} W"
)

st.markdown("---")

# SERVER RESOURCE UTILIZATION
st.header("🖥️ Server Resource Monitoring")

fig = px.bar(
    data,
    x="Server_ID",
    y=[
        "CPU_Usage",
        "Memory_Usage",
        "Storage_Usage"
    ],
    barmode="group",
    title="Resource Utilization by Server",
    labels={
        "value": "Usage (%)",
        "variable": "Resource"
    }
)

st.plotly_chart(fig, width="stretch")

# CPU ANALYSIS
st.markdown("---")
st.header("⚙️ CPU Performance")

fig_cpu = px.bar(
    data,
    x="Server_ID",
    y="CPU_Usage",
    title="CPU Usage Distribution",
    color="CPU_Usage",
    color_continuous_scale="Reds"
)

st.plotly_chart(fig_cpu, width="stretch")

# MEMORY ANALYSIS
st.header("💾 Memory Performance")

fig_memory = px.bar(
    data,
    x="Server_ID",
    y="Memory_Usage",
    title="Memory Usage Distribution",
    color="Memory_Usage",
    color_continuous_scale="Blues"
)

st.plotly_chart(fig_memory, width="stretch")

# OVERLOAD DETECTION
st.markdown("---")
st.header("⚠️ Overload Detection")

overloaded = data[
    (data["CPU_Usage"] >= 80) |
    (data["Memory_Usage"] >= 85)
]

if not overloaded.empty:

    st.error(
        f"{len(overloaded)} overloaded servers detected."
    )

    st.dataframe(
        overloaded,
        width="stretch"
    )

else:

    st.success("No overloaded servers detected.")

# UNDERUTILIZATION DETECTION
st.markdown("---")
st.header("💡 Underutilization Analysis")

underused = data[
    (data["CPU_Usage"] <= 25) &
    (data["Memory_Usage"] <= 30)
]

if not underused.empty:

    st.warning(
        f"{len(underused)} potentially underutilized servers."
    )

    st.dataframe(
        underused,
        width="stretch"
    )

else:

    st.success("No underutilized servers detected.")

# POWER CONSUMPTION
st.markdown("---")
st.header("⚡ Energy Analysis")

fig_power = px.bar(
    data,
    x="Server_ID",
    y="Power_Consumption",
    title="Illustrative Power Consumption",
    color="Power_Consumption",
    color_continuous_scale="Greens"
)

st.plotly_chart(fig_power, width="stretch")

st.metric(
    "Average Power Consumption",
    f"{data['Power_Consumption'].mean():.2f} W"
)

# NETWORK ANALYSIS
st.markdown("---")
st.header("🌐 Network Performance")

fig_network = px.bar(
    data,
    x="Server_ID",
    y="Network_Usage",
    title="Network Utilization"
)

st.plotly_chart(fig_network, width="stretch")

# WORKLOAD ANALYSIS
st.markdown("---")
st.header("🧠 Workload Behaviour Analysis")

data["Average_Load"] = data[
    [
        "CPU_Usage",
        "Memory_Usage",
        "Network_Usage"
    ]
].mean(axis=1)

fig_workload = px.bar(
    data,
    x="Server_ID",
    y="Average_Load",
    title="Average Workload by Server",
    color="Average_Load",
    color_continuous_scale="Viridis"
)

st.plotly_chart(fig_workload, width="stretch")

# FAILURE WARNING
st.markdown("---")
st.header("🚨 Infrastructure Health Warnings")

warnings = data[
    (data["CPU_Usage"] >= 95) |
    (data["Memory_Usage"] >= 95) |
    (data["Storage_Usage"] >= 95)
]

if not warnings.empty:

    st.error("Critical resource usage detected!")

    st.dataframe(
        warnings,
        width="stretch"
    )

else:

    st.success("No critical resource usage detected.")

# COMPLETE SERVER DATA
st.markdown("---")
st.header("📋 Complete Server Information")

st.dataframe(
    data,
    width="stretch"
)

# FOOTER
st.markdown("---")

st.caption(
    "CloudSage | Intelligent Cloud Infrastructure "
    "Monitoring and Resource Analysis"
)

st.caption(
    "Research prototype using simulated cloud server data."
)