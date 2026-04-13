import streamlit as st
import pandas as pd
from PIL import Image

st.set_page_config(page_title="Rainfall Prediction", layout="wide")

page = st.sidebar.selectbox("Menu", ["Home", "7-Day Forecast", "30-Day Forecast"])

# HOME PAGE
if page == "Home":
    st.title("🌧️ Rainfall Prediction Dashboard")

    st.write("Rainfall Analysis (1981–2017)")

    img = Image.open("rainfall_charts.png")
    st.image(img, use_container_width=True)

# 7 DAY FORECAST
elif page == "7-Day Forecast":
    st.title("📅 7-Day Forecast")

    img = Image.open("rainfall_forecast.png")
    st.image(img, use_container_width=True)

    df = pd.read_csv("rainfall_forecast_7day.csv")
    st.dataframe(df)

# 30 DAY FORECAST
elif page == "30-Day Forecast":
    st.title("📆 30-Day Forecast")

    img = Image.open("rainfall_forecast_30day.png")
    st.image(img, use_container_width=True)

    df = pd.read_csv("rainfall_forecast_30day.csv")
    st.dataframe(df)