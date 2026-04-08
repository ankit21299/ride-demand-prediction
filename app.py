import streamlit as st
import numpy as np
from datetime import datetime
import pandas as pd

# 🔥 Page config
st.set_page_config(page_title="Ride Demand Dashboard", layout="wide")

# 🔥 Animated Background + UI CSS
st.markdown("""
<style>

/* 🔥 Animated Gradient Background */
.stApp {
    background: linear-gradient(-45deg, #0f2027, #203a43, #2c5364, #000000);
    background-size: 400% 400%;
    animation: gradientBG 10s ease infinite;
}

@keyframes gradientBG {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

/* 🔥 Main Heading */
.main-title {
    font-size: 55px;
    font-weight: bold;
    text-align: center;
    color: white;
    margin-top: -20px;
    animation: glow 2s ease-in-out infinite alternate;
}

@keyframes glow {
    from { text-shadow: 0 0 10px #00ffaa; }
    to { text-shadow: 0 0 35px #00ffaa; }
}

/* 🔥 Sub Heading */
.sub-title {
    font-size: 30px;
    font-weight: bold;
    color: #ffffff;
    margin-top: 30px;
}

/* 🔥 Cards */
.card {
    padding: 20px;
    border-radius: 15px;
    background: rgba(31, 41, 55, 0.8);
    box-shadow: 0px 4px 15px rgba(0,0,0,0.5);
    text-align: center;
}

.metric {
    font-size: 25px;
    color: #00FFAA;
}

</style>
""", unsafe_allow_html=True)

# 🔥 MAIN HEADING
st.markdown('<p class="main-title">🚕 REAL TIME RIDE DEMAND PREDICTION SYSTEM</p>', unsafe_allow_html=True)

# 🔥 SUB HEADING
st.markdown('<p class="sub-title">📊 Dashboard</p>', unsafe_allow_html=True)

# 🔥 IST Time
ist_time = datetime.utcnow() + pd.Timedelta(hours=5, minutes=30)
hour = ist_time.hour

# 🔥 Dummy Data
temperature = np.random.randint(25, 40)
windspeed = np.random.randint(5, 20)
prediction = np.random.randint(150, 300)

# 🔥 KPI Cards
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"""
    <div class="card">
        <h3>⏰ Current Time (IST)</h3>
        <p class="metric">{ist_time.strftime("%I:%M %p")}</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="card">
        <h3>🌡 Temperature</h3>
        <p class="metric">{temperature}°C</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="card">
        <h3>💨 Wind Speed</h3>
        <p class="metric">{windspeed} km/h</p>
    </div>
    """, unsafe_allow_html=True)

# 🔥 Prediction
st.markdown("## 📊 Predicted Demand")

st.markdown(f"""
<div class="card">
    <h2 style="color:white;">Estimated Rides</h2>
    <h1 style="color:#00FFAA;">{prediction}</h1>
</div>
""", unsafe_allow_html=True)

# 🔥 Hourly Data
hourly_data = pd.DataFrame({
    "Hour": list(range(24)),
    "Demand": np.random.randint(100, 300, 24)
})

# 🔥 KPI Metrics
st.markdown("## ⚡ Key Insights")

col4, col5, col6 = st.columns(3)

col4.metric("Max Demand", max(hourly_data["Demand"]))
col5.metric("Min Demand", min(hourly_data["Demand"]))
col6.metric("Avg Demand", int(hourly_data["Demand"].mean()))

# 🔥 Charts
st.markdown("## 📈 Demand Trend")
st.line_chart(hourly_data.set_index("Hour"))

st.markdown("## 📊 Demand by Hour")
st.bar_chart(hourly_data.set_index("Hour"))

# 🔥 Map
st.markdown("## 🗺️ Demand Locations")

map_data = pd.DataFrame({
    'lat': [28.61, 28.70, 28.55, 28.65],
    'lon': [77.23, 77.10, 77.30, 77.20]
})

st.map(map_data)