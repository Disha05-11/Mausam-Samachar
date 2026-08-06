import streamlit as st
import requests
from dotenv import load_dotenv
import os

load_dotenv()  # Load environment variables from .env file


st .set_page_config(page_title='Weather App', page_icon=':cloud:', layout='wide')

st.title('Mausam 🌤 Samachar')

st.write('💅 Mausam Samachar: Avoid the plot twist. Get ur city`s live weather update before u head out')

city = st.text_input('Enter your city name:')

API_KEY = os.getenv('API_KEY') 
API_URL = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric'



if st.button('Get Weather'):
    response = requests.get(API_URL)
    if (response.status_code == 200):
        st.success('Weather data fetched successfully!')
        data = response.json()

        # EXTRACT DATA
        temperature = data['main']['temp']
        humidity = data['main']['humidity']
        wind_speed = data['wind']['speed']
        weather = data['weather'][0]['main']

        st.subheader(f'Weather in {city.capitalize()}')
        # CREATE COLUMNS FOR DISPLAY
        col1, col2, col3, col4 = st.columns(4)
        # DISPLAY DATA IN UI 

        col1.metric('Temperature🥵' , f'{temperature}°C')
        col2.metric('Humidity💦', f'{humidity}%')
        col3.metric('Wind Speed💨' ,f'{wind_speed} m/s')
        col4.metric('Weather⛅', f'{weather}')
    else:
        st.error('City not found. Please check the city name and try again.')
        