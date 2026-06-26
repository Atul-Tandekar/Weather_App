import requests
import streamlit as st
from dotenv import load_dotenv
import os
load_dotenv()

API_KEY = os.getenv("WEATHER_API_KEY") 

st.set_page_config(page_title="Weather App",
                   page_icon="⛅", layout="wide")
st.title("Weather App⛅")
st.write("Enter a city name to get the current weather information.")
city = st.text_input("Enter the city name")

API_URL = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"


if st.button("Click Me"):
    response = requests.get(API_URL)
    if response.status_code == 200:
        st.success("Weather Data Fetched Successfully!")
        data = response.json()

        name = data["name"]
        country = data["sys"]["country"]
        temperature = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        speed = data["wind"]["speed"]
        weather = data["weather"][0]["main"]

        st.subheader(f"{name}, {country}")
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Weather",f"⛅{weather}")
        col2.metric("Temperature",f"🌡{temperature}°C")
        col3.metric("Wind Speed",f"💨{speed}m/s")
        col4.metric("Humidity",f"💧{humidity}%")

    else:
        st.error("Please Enter Valid City Name")
        