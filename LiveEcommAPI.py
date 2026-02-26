import requests
import streamlit as st
import json

st.title('Fake Ecommerce API')
response=requests.get('https://api.escuelajs.co/api/v1/products')
data_product=response.json()
for i in data_product:
    st.subheader(i['title'])
    st.write(i['slug'])
    st.write(i['description'])
    st.write(i['price'])
    st.image(img_url := i['images'][0])
    



