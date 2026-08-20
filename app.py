import streamlit as st
from PIL import Image

st.title("HOLAA!!! Mi nombre es Steve B")

st.header("Aqui en este espaico esta haciendo mucho calor")
st.write("Medellín basta")
image = Image.open('Perroventi.jpg')
st.image(image, caption= 'perro ventilador')

texto= st.text_input('escribe algo', 'perra')
st.write('El texto escrito es', texto)

