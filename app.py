import streamlit as st
import folium
from streamlit_folium import st_folium

st.set_page_config(page_title="Public Transport Tracker", layout="wide")
st.title("🚌 Kolkata Public Transport Tracking System")
st.markdown("Track buses and metro locations in real-time (demo).")

st.sidebar.header("Controls")

transport_type = st.sidebar.selectbox(
    "Select Transport Type",
    ["Bus", "Metro"]
)

# Dummy live coordinates for demo
sample_locations = {
    "Bus": [
        {"name": "Bus 12C", "lat": 22.5726, "lon": 88.3639},   # Esplanade
        {"name": "Bus 45B", "lat": 22.5850, "lon": 88.3460},   # Shyambazar
        {"name": "Bus 235", "lat": 22.4900, "lon": 88.3275},   # Tollygunge
    ],
    "Metro": [
        {"name": "Metro 1", "lat": 22.5800, "lon": 88.3500},   # Girish Park
        {"name": "Metro 2", "lat": 22.5206, "lon": 88.3468},   # Kalighat
        {"name": "Metro 3", "lat": 22.4950, "lon": 88.3240},   # Netaji
    ]
}

# Map Initialization
kolkata_coords = [22.5726, 88.3639]  # Center: Kolkata
m = folium.Map(location=kolkata_coords, zoom_start=12)

# Plot markers
for loc in sample_locations[transport_type]:
    folium.Marker(
        [loc["lat"], loc["lon"]],
        popup=f"{loc['name']} ({transport_type})",
        tooltip=loc["name"],
        icon=folium.Icon(color="blue" if transport_type == "Bus" else "red", icon="info-sign")
    ).add_to(m)

# Display Map

st_data = st_folium(m, width=900, height=600)

# Footer

st.markdown("---")
st.markdown("🚏 Data is hardcoded by us...later we will connect it to the aiml model.")
