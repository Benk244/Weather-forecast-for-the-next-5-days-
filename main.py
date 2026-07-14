
import streamlit as st

st.title('Weather forcast for the next days')
place = st.text_input('Place')
days = st.slider('Forcast days', min_value=1, max_value=5, help = 'select the no of the forcasted  days')

option = st.selectbox('Select data to view : ', options = ['Temperature', 'Sky'])

st.subheader(f'{option} for the next {days} days in {place}')

