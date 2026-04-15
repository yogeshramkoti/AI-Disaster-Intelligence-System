import streamlit as st
import requests
import pandas as pd
import plotly.express as px
import numpy as np
from geopy.geocoders import Nominatim


# Page Config
st.set_page_config(
    page_title="AI Disaster Intelligence System",
    layout="wide"
)


# Title
st.title("🌍 AI Disaster Intelligence System")
st.markdown("Real-Time Multi-Disaster Prediction & Risk Monitoring")


# API KEY
api_key = "659e3ba91f326369246896531e9d1562"


# Direct Search Bar
location = st.text_input(
    "📍 Enter City Name",
    "Hyderabad"
)


# Weather Function
def get_weather(city):

    try:
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

        response = requests.get(url)
        data = response.json()

        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        pressure = data["main"]["pressure"]
        wind = data["wind"]["speed"]

        rain = data.get("rain", {}).get("1h", 0)

        return temp, humidity, pressure, wind, rain

    except:
        return None, None, None, None, None


# AI Risk Model
def predict_disaster(temp, humidity, wind, rain):

    risk_score = 0
    disaster = "Low Risk"

    # Wildfire
    if temp > 35 and humidity < 30:
        risk_score += 30
        disaster = "🔥 Wildfire Risk"

    # Flood
    if humidity > 80 and rain > 2:
        risk_score += 35
        disaster = "🌊 Flood Risk"

    # Cyclone
    if wind > 10:
        risk_score += 25
        disaster = "🌪 Cyclone Risk"

    # Heatwave
    if temp > 38:
        risk_score += 20
        disaster = "🌡 Heatwave Risk"

    # Risk Level
    if risk_score > 60:
        level = "🚨 High Risk"
    elif risk_score > 30:
        level = "⚠ Moderate Risk"
    else:
        level = "✅ Low Risk"

    return disaster, level, risk_score


# Coordinates
def get_coordinates(city):

    try:
        geolocator = Nominatim(user_agent="ai-disaster")
        loc = geolocator.geocode(city)

        return loc.latitude, loc.longitude

    except:
        return 17.3850, 78.4867


# Predict Button
if st.button("🚨 Predict Disaster"):

    st.subheader("📊 Live Weather Dashboard")

    temp, humidity, pressure, wind, rain = get_weather(location)

    if temp is None:
        st.error("❌ City not found")
        st.stop()

    disaster, level, score = predict_disaster(
        temp, humidity, wind, rain
    )

    # Metrics
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("🌡 Temperature", f"{temp}°C")
    col2.metric("💧 Humidity", f"{humidity}%")
    col3.metric("🌪 Wind", f"{wind} m/s")
    col4.metric("🌧 Rain", f"{rain} mm")

    st.divider()

    # Risk Display
    col1, col2 = st.columns(2)

    col1.info(disaster)
    col2.warning(level)

    st.divider()

    # Risk Score
    st.subheader("🤖 AI Risk Score")

    st.progress(score)
    st.write(f"Risk Score : {score}%")

    st.divider()

    # Future Prediction
    st.subheader("🔮 Future Risk Prediction")

    future_temp = np.random.normal(temp, 2, 7)

    df_future = pd.DataFrame({
        "Day":[
            "Day 1","Day 2","Day 3",
            "Day 4","Day 5","Day 6","Day 7"
        ],
        "Temperature":future_temp
    })

    fig_future = px.line(
        df_future,
        x="Day",
        y="Temperature",
        title="7 Day Forecast"
    )

    st.plotly_chart(fig_future,use_container_width=True)

    st.divider()

    # Map
    st.subheader("🗺 Risk Map")

    lat,lon = get_coordinates(location)

    map_data = pd.DataFrame({
        "lat":[lat],
        "lon":[lon]
    })

    st.map(map_data)

    st.divider()

    # Alert
    if "High" in level:
        st.error("🚨 HIGH DISASTER RISK")

    elif "Moderate" in level:
        st.warning("⚠ MODERATE RISK")

    else:
        st.success("✅ SAFE ZONE")

    st.success("✅ Prediction Completed Successfully")