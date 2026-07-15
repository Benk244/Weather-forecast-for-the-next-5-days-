
import requests

#API_KEY1 = '141710af2113bab9f55ef73e1bcd33d5'
API_KEY = '96232939e9675495c2e8d4ab957b8703'

def get_data(place,forecast_days=None, kind=None):

   url = f'https://api.openweathermap.org/data/2.5/weather?q={place}&appid={API_KEY}'
   response = requests.get(url)
   data= response.json()
   filtered_data = data['list']
   nr_values = 8 * forecast_days
   filtered_data = filtered_data[:nr_values]
   if kind == None:'Temperature'
   filtered_data=[dic['main']['temp'] for dic in filtered_data]
   if kind == 'Sky':
      filtered_data = [dic['weather'][0]['main'] for dic in filtered_data]

   return filtered_data

if __name__== '__main__':
    print(get_data(place='Melbourne'))
