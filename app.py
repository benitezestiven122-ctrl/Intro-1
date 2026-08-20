import streamlit as st
from PIL import Image

st.title("HOLAA!!! Mi nombre es Steve B")

st.header("Aqui en este espaico esta haciendo mucho calor")
st.write("Medellín basta")
image = Image.open('Perroventi.jpg')
st.image(image, caption= 'perro ventilador')

texto= st.text_input('escribe algo', 'perra')
st.write('El texto escrito es', texto)

st.subheader("ahora usamos 2 columnas")
col1, col2 = st.columns(2)

with col1:
    st.subheader("Esta es la primera columna")
    st.write("Las interfaces multimodales mejoran la experiencia de usuario")
    resp = st.checkbox('Estoy de acuerdo')
    if resp:
      st.write('Correcto!')
      
with col2:
      st.subheader("Esta es la segunda columna")
      modo = st.radio("Que Modalidad es la principal en tu interfaz", ('Visual', 'auditiva', 'Táctil'))
      if modo == 'Visual':
        st.write('La vista es fundamental para tu interfaz')
      if modo == 'auditiva':
        st.write('La audición es fundamental para tu interfaz')
      if modo == 'Táctil':
        st.write('El tacto es fundamental para tu interfaz')
