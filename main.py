from cProfile import label
from backend import get_data
import streamlit as st
import plotly_express as px

st.title('Weather forcast for the next days')
place = st.text_input('Place: ')
days = st.slider('Forecast days', min_value=1, max_value=5, help = 'select the no of the forecasted  days')

option = st.selectbox('Select data to view : ',('Temperature', 'Sky'))

st.subheader(f'{option} for the next {days} days in {place}')

if place:
    try:
        filtered_data = get_data(place, days)
        if option == 'Temperature':
            temperatures = [dict['main']['temp'] /10 for dict in filtered_data]
            dates = [dict['dt_txt'] for dict in filtered_data]
            figure = px.line(x=dates, y=temperatures , labels={'x' : 'Date', 'y' :'temperature (C)'})
            st.plotly_chart(figure)
        if option == 'Sky':
            images ={'Clear':'images/clear.png','Clouds':'images/cloud.png','Rain':'images/rain.png','Snow':'images/snow.png'}
            Sky_conditions = [dict['weather'][0]['main'] for dict in filtered_data]
            image_paths = [images[condition] for condition in Sky_conditions]
            st.image(image_paths, width=115)
    except KeyError:
     st.write('That place does not exits')