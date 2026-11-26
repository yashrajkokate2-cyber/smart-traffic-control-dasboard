
import streamlit as st
import random
import pandas as pd

# PAGE SETTINGS
st.set_page_config(
    page_title="Smart Traffic Control",
    page_icon="🚦",
    layout="wide"
)

# TITLE
st.title("🚦 Smart Traffic Control System")
st.caption("Traffic Monitoring | Adaptive Signals | Ambulance Priority")

# ROADS
roads = ["North", "South", "East", "West"]

# TRAFFIC CLASSIFICATION
def traffic_status(value):
    if value <= 3:
        return "LOW"
    elif value <= 6:
        return "MEDIUM"
    else:
        return "HIGH"

# SIGNAL TIMING
def green_time(value):
    if value <= 3:
        return 10
    elif value <= 6:
        return 20
    else:
        return 30

# SIMULATED SENSOR DATA
if "traffic" not in st.session_state:
    st.session_state.traffic = {
        road: random.randint(0, 10)
        for road in roads
    }

# AMBULANCE SETTINGS
if "ambulance" not in st.session_state:
    st.session_state.ambulance = False

if "ambulance_road" not in st.session_state:
    st.session_state.ambulance_road = "North"

# REFRESH BUTTON
if st.button("🔄 Update Traffic Readings"):
    st.session_state.traffic = {
        road: random.randint(0, 10)
        for road in roads
    }

traffic = st.session_state.traffic

# NORMAL TRAFFIC SELECTION
normal_road = max(traffic, key=traffic.get)

# PRIORITY REQUEST SELECTION
if st.session_state.ambulance:
    selected_road = st.session_state.ambulance_road
else:
    selected_road = normal_road

# SUMMARY METRICS
st.subheader("System Overview")

c1, c2, c3 = st.columns(3)

c1.metric("Roads Monitored", "4")
c2.metric("Busiest Road", normal_road)
c3.metric("Selected Road", selected_road)

st.divider()

# ROAD CARDS
st.subheader("Road Traffic Monitoring")

cols = st.columns(4)

for i, road in enumerate(roads):

    value = traffic[road]
    status = traffic_status(value)

    with cols[i]:
        st.markdown(f"### {road} Road")
        st.metric("Traffic Density", f"{value}/10")
        st.progress(value / 10)
        st.write("Density Level:", status)

        if road == selected_road:
            st.success("🟢 GREEN — Selected")
        else:
            st.error("🔴 RED — Waiting")

        st.info(f"Demo green time: {green_time(value)} seconds")

st.divider()

# TRAFFIC GRAPH
st.subheader("Traffic Density Comparison")

chart_data = pd.DataFrame({
    "Road": roads,
    "Density": [traffic[road] for road in roads]
})

st.bar_chart(
    chart_data,
    x="Road",
    y="Density"
)

st.divider()

# AMBULANCE PRIORITY
st.subheader("🚑 Ambulance Priority")

ambulance_road = st.selectbox(
    "Select ambulance approach road",
    roads
)

if st.button("Request Ambulance Priority"):

    st.session_state.ambulance = True
    st.session_state.ambulance_road = ambulance_road

    st.warning(
        f"Ambulance priority requested for {ambulance_road} Road"
    )

if st.button("Clear Ambulance Priority"):

    st.session_state.ambulance = False

    st.info("Ambulance priority request cleared.")

if st.session_state.ambulance:
    st.warning(
        f"🚑 PRIORITY REQUEST ACTIVE — "
        f"{st.session_state.ambulance_road} ROAD"
    )
else:
    st.success("Normal traffic mode active")

st.divider()

# SYSTEM INFORMATION
st.subheader("System Information")

st.write("Dashboard Status: Online")
st.write("Data Source: Simulated sensor data")
st.write("Controller: Python dashboard prototype")
st.write("Hardware Status: Not connected")
