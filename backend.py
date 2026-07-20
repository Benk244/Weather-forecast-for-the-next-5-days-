
import requests
import streamlit as st

API_KEY = '96232939e9675495c2e8d4ab957b8703'

def get_data(place,forecast_days=None):

   url = f'http://api.openweathermap.org/data/2.5/forecast?q={place}&appid={API_KEY}'
   response = requests.get(url)
   data= response.json()
   filtered_data = data["list"]
   nr_values = 8 * forecast_days
   filtered_data = filtered_data[:nr_values]
   return filtered_data

if __name__=='__main__':
    print(get_data(place='Melbourne', forecast_days=5))
