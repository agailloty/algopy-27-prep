import streamlit as st

st.set_page_config(page_title="Station météo", layout="wide")
st.title("Station météo")
st.write("Explorez les températures de la semaine.")

ville = st.sidebar.selectbox("Ville", ["Paris", "Lyon", "Lille"])
st.write("Ville sélectionnée :", ville)
