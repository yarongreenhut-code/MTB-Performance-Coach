import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="MTB Performance Coach",
    page_icon="🚵",
    layout="wide"
)

st.title("🚵 MTB Performance Coach")
st.subheader("Yaron's Personal Training Dashboard")

# Rider settings
st.sidebar.header("Rider Settings")

ftp = st.sidebar.number_input(
    "FTP (Watts)",
    min_value=1,
    value=240
)

weight = st.sidebar.number_input(
    "Weight (kg)",
    min_value=1.0,
    value=85.0
)

# Main dashboard
st.header("📊 Performance Overview")

col1, col2, col3 = st.columns(3)

col1.metric("FTP", f"{ftp} W")
col2.metric("Weight", f"{weight:.1f} kg")
col3.metric(
    "Power-to-Weight",
    f"{ftp / weight:.2f} W/kg"
)

st.divider()

# Power zones
st.header("⚡ Cycling Power Zones")

zones = [
    ("Z1 - Recovery", 0, 0.55),
    ("Z2 - Endurance", 0.55, 0.75),
    ("Z3 - Tempo", 0.75, 0.90),
    ("Z4 - Threshold", 0.90, 1.05),
    ("Z5 - VO2 Max", 1.05, 1.20),
    ("Z6 - Anaerobic", 1.20, 1.50),
    ("Z7 - Neuromuscular", 1.50, None),
]

zone_data = []

for name, lower, upper in zones:
    minimum = round(ftp * lower)

    if upper is None:
        power_range = f"{minimum} W and above"
    else:
        maximum = round(ftp * upper)
        power_range = f"{minimum} - {maximum} W"

    zone_data.append({
        "Training Zone": name,
        "Power Range": power_range
    })

st.dataframe(
    pd.DataFrame(zone_data),
    use_container_width=True,
    hide_index=True
)

st.divider()

# Training overview
st.header("🚴 Training Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Weekly Distance", "—")
col2.metric("Training Hours", "—")
col3.metric("Elevation Gain", "—")
col4.metric("Training Load", "—")

st.info(
    "Garmin Connect synchronization is not configured yet. "
    "Training statistics will appear after importing rides."
)

st.divider()

st.header("🔗 Garmin Connect")

st.warning("Garmin synchronization: Not connected")

st.success("MTB Performance Coach Version 1 is ready!")

