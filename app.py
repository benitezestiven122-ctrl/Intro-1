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
col1, col2 = st.columns(2

with col1:
    st.subheader("esta es la columna 1")
    st.write("las interfases empeoran la vidad")
    resp = st.check('Estoy de acuerdo')
    if resp:
      st.write('correcto')

with col2:
    st.subheader("esta es la segunda columna")
    modo = st.radio("cual es tu modalidad", ('Visual', 'auditiva', 'Tactil'))
    if modo == 'Visual':
        st.write('la vista fundamental para tu interfaz')
    if modo == 'auditiva':
        st.write('la audicion fundamental para tu interfaz')
    if modo == 'Tactil':
        st.write('el tacto fundamental para tu interfaz')
