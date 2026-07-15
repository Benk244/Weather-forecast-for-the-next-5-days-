from cProfile import label
from backend import get_data
import streamlit as st
import plotly_express as px

st.title('Weather forcast for the next days')
place = st.text_input('Place')
days = st.slider('Forcast days', min_value=1, max_value=5, help = 'select the no of the forcasted  days')

option = st.selectbox('Select data to view : ', options = ['Temperature', 'Sky'])

st.subheader(f'{option} for the next {days} days in {place}')

data = get_data(place, days, option)


d,t = get_data(days)

figure = px.line(x=d, y=t , labels={'x' : 'Date', 'y' :'temperature (C)'})
st.plotly_chart(figure)
