import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Smart Parking Dashboard",
    page_icon="🚗",
    layout="wide"
)

# ---------------- LOAD DATA ----------------
@st.cache_data
def load_data():
    df = pd.read_csv("parkingStream.csv")
    df["Timestamp"] = pd.to_datetime(df["Timestamp"])
    return df

df = load_data()

# ---------------- SIDEBAR ----------------
st.sidebar.title("🚦 Smart Parking System")
st.sidebar.markdown("Real-time Parking Analytics")

vehicle_filter = st.sidebar.multiselect(
    "Select Vehicle Type",
    options=df["VehicleType"].unique(),
    default=df["VehicleType"].unique()
)

traffic_filter = st.sidebar.multiselect(
    "Traffic Condition",
    options=df["TrafficConditionNearby"].unique(),
    default=df["TrafficConditionNearby"].unique()
)

filtered_df = df[
    (df["VehicleType"].isin(vehicle_filter)) &
    (df["TrafficConditionNearby"].isin(traffic_filter))
]

# ---------------- HEADER ----------------
st.title("🚗 Smart Parking Prediction Dashboard")
st.markdown(
    """
    This dashboard provides insights into **parking occupancy, capacity usage,
    traffic conditions, and vehicle patterns** to support smart city planning.
    """
)

# ---------------- METRICS ----------------
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Parking Locations", filtered_df["SystemCodeNumber"].nunique())
col2.metric("Total Capacity", int(filtered_df["Capacity"].sum()))
col3.metric("Total Occupancy", int(filtered_df["Occupancy"].sum()))
col4.metric(
    "Average Occupancy %",
    f"{(filtered_df['Occupancy'].sum() / filtered_df['Capacity'].sum()) * 100:.2f}%"
)

# ---------------- CHARTS ----------------
st.markdown("## 📊 Visual Analytics")

col5, col6 = st.columns(2)

# Occupancy by Vehicle Type
fig1 = px.bar(
    filtered_df,
    x="VehicleType",
    y="Occupancy",
    color="VehicleType",
    title="Occupancy by Vehicle Type"
)
col5.plotly_chart(fig1, use_container_width=True)

# Traffic vs Queue Length
fig2 = px.box(
    filtered_df,
    x="TrafficConditionNearby",
    y="QueueLength",
    color="TrafficConditionNearby",
    title="Queue Length vs Traffic Condition"
)
col6.plotly_chart(fig2, use_container_width=True)

# ---------------- TIME SERIES ----------------
st.markdown("## ⏱️ Occupancy Trend Over Time")

time_fig = px.line(
    filtered_df.sort_values("Timestamp"),
    x="Timestamp",
    y="Occupancy",
    color="SystemCodeNumber",
    title="Parking Occupancy Over Time"
)
st.plotly_chart(time_fig, use_container_width=True)

# ---------------- MAP ----------------


# ---------------- DATA PREVIEW ----------------
with st.expander("📄 View Dataset"):
    st.dataframe(filtered_df)

