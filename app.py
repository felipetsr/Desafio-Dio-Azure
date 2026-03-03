import streamlit as st
def configure_interface():
    st.title("upload do arquivo DIO - desafio 1 - Azure - Fake docs")
    uploaded_file = st.file_uploader("Escolha um arquivo", type=["png", "jpg", "jpeg"])
    