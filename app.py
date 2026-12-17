import streamlit as st
import requests
from dotenv import load_dotenv
import os

load_dotenv() 
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")
st.set_page_config(
    page_title="Weather App",
    page_icon="🌤️",
    layout="wide"
)

st.title("Weather App 🌤️")
st.write("This app provides weather information for a given location.")
city = st.text_input("Enter the city name ")
API_URL = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric"
if(st.button('Get Weather')):
    response = requests.get(API_URL)
    if(response.status_code == 200):
        data = response.json()
        st.success("Weather data fetched successfully!")


    #fetch the weather details in variables
        temperature = data['main']['temp']
        humidity = data['main']['humidity']
        wind_speed = data['wind']['speed']
        weather = data['weather'][0]['main']
        name = data['name'] 
        country = data['sys']['country']

        col1, col2, col3 = st.columns(3)
        col4, col5, col6 = st.columns(3)
        col1.metric("Temperature", f"🌡️{temperature} °C")
        col2.metric("Humidity", f"💧{humidity} %")
        col3.metric("Wind Speed", f"🍃{wind_speed} m/s")
        col4.metric("Weather", f"🌤️{weather}")
        col5.metric("City", f"🏙️{name}")
        col6.metric("Country", f"🏠🗺️{country}")
    else:
        st.error("City not found. Please enter a valid city name.")