import streamlit as st
import folium
from streamlit_folium import st_folium
import random
from uiux import apply_custom_style, render_info_panel
from PIL import Image

# --- 1. DATA: 20 BENGALURU HOTSPOTS ---
LOCATIONS = {
    "Silk Board": [12.9176, 77.6233], "Hebbal Flyover": [13.0358, 77.5970],
    "Tin Factory": [12.9940, 77.6753], "Ecospace ORR": [12.9237, 77.6805],
    "Marathahalli": [12.9524, 77.7023], "Majestic Junction": [12.9767, 77.5713],
    "MG Road Metro": [12.9733, 77.6117], "Indiranagar 100ft": [12.9719, 77.6412],
    "Dairy Circle": [12.9385, 77.5908], "Jayadeva Hospital": [12.9217, 77.5932],
    "Whitefield ITPL": [12.9698, 77.7500], "Electronic City Ph1": [12.8452, 77.6632],
    "Bannerghatta Road": [12.8950, 77.5970], "Mysore Road Gate": [12.9537, 77.5427],
    "Goraguntepalya": [13.0285, 77.5406], "Koramangala 80ft": [12.9352, 77.6245],
    "Yeshwanthpur TTMC": [13.0236, 77.5529], "Sarjapur Road": [12.9105, 77.6750],
    "Manyata Tech Park": [13.0451, 77.6204], "Hope Farm Circle": [12.9841, 77.7517]
}

apply_custom_style()

# Session State for Location
if 'selected_junc' not in st.session_state:
    st.session_state.selected_junc = "Silk Board"

@st.cache_data(ttl=60)
def get_nbti_intel(rain, hazard, ambulance, pedestrian):
    data = {}
    for name in LOCATIONS.keys():
        jam = random.randint(20, 50)
        if rain: jam += 35
        if hazard: jam += 15
        if ambulance: jam = max(8, jam - 45) 
        
        jam = min(100, jam)
        status = "CRITICAL" if jam > 75 else "HEAVY" if jam > 50 else "STABLE"
        data[name] = {
            "jam": jam, "count": random.randint(12, 160), "wait": random.randint(20, 310),
            "status": status, "co2": round(jam * 0.05, 1),
            "action": "EMERGENCY CLEARANCE" if ambulance else "AVOID - REROUTE" if jam > 70 else "OPTIMAL FLOW"
        }
    return data

# --- SIDEBAR: SYSTEM CONTROLS ---
with st.sidebar:
    st.markdown("### 🛠️ System Controls")
    rain = st.toggle("🌧️ Monsoon Mode")
    hazard = st.toggle("🕳️ Hazard Awareness")
    ambulance = st.toggle("🚨 Green Corridor")
    pedestrian = st.toggle("🚶 Pedestrian Priority")
    st.divider()
    st.metric("Global Network Efficiency", "94.2%", "+2.1%")
    st.caption("Nexus Flow © 2026 | Team Leader: Ayush Raj")

# --- HEADER WITH LOGO ---
col_logo1, col_logo2, col_logo3 = st.columns([1, 2, 1])
with col_logo2:
    try:
        logo = Image.open("logo (1).png")
        st.image(logo, use_container_width=True)
    except:
        st.header("NBTI COMMAND CENTER")

st.markdown('<div class="header-container" style="text-align:center; margin-top:-20px;"><div style="color:#94A3B8; font-size:1.1rem; font-weight:600;">Azure AI-Powered Urban Resiliency & Demand-Based Control</div></div>', unsafe_allow_html=True)

intel_data = get_nbti_intel(rain, hazard, ambulance, pedestrian)

col1, col2 = st.columns([1.6, 2.4], gap="large")

with col1:
    st.markdown("### 📍 Intelligence Hub")
    choice = st.selectbox("Analyze Active Junction:", list(LOCATIONS.keys()), index=list(LOCATIONS.keys()).index(st.session_state.selected_junc))
    st.session_state.selected_junc = choice
    
    render_info_panel(st.session_state.selected_junc, intel_data[st.session_state.selected_junc], ambulance, pedestrian)
    
    st.write("")
    if st.button(f"⚡ Optimize Signal Logic at {st.session_state.selected_junc}", use_container_width=True):
        st.toast(f"IoT Synchronization Successful for {st.session_state.selected_junc}")

with col2:
    st.markdown("### 🌐 Live Digital Twin")
    m = folium.Map(location=LOCATIONS[st.session_state.selected_junc], zoom_start=13, tiles="cartodbpositron", zoom_control=False)
    
    for name, coords in LOCATIONS.items():
        stats = intel_data[name]
        # Dynamic marker coloring based on traffic status
        color = "blue" if (ambulance and name == st.session_state.selected_junc) else "red" if stats['jam'] > 75 else "orange" if stats['jam'] > 50 else "green"
        
        folium.Circle(location=coords, radius=850, color=color, fill=True, fill_opacity=0.35, weight=0, tooltip=name).add_to(m)
        folium.Marker(coords, icon=folium.Icon(color=color, icon="info-sign"), popup=name).add_to(m)

    # Large-scale map for spatial analysis
    map_data = st_folium(m, width=900, height=700, key="nbti_final_sim_v1")
    
    if map_data['last_object_clicked_popup']:
        clicked_name = map_data['last_object_clicked_popup']
        if clicked_name in LOCATIONS:
            st.session_state.selected_junc = clicked_name
            st.rerun()

st.markdown("---")
st.caption("Nexus Flow Allied with UN SDG 11: Sustainable Cities and Communities")