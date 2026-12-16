import streamlit as st

st.set_page_config(page_title="Station météo", layout="wide")
st.title("Station météo")
st.write("Explorez les températures de la semaine.")

ville = st.sidebar.selectbox("Ville", ["Paris", "Lyon", "Lille"])
minimum = st.sidebar.slider("Température minimale (°C)", 0, 30, 20)
st.write("Ville sélectionnée :", ville)

temperatures = {
    "Paris": [18, 21, 20, 23, 22, 17, 19],
    "Lyon": [20, 24, 23, 26, 25, 21, 22],
    "Lille": [16, 18, 19, 20, 18, 15, 17],
}
mesures = [
    {"Jour": jour, "Température (°C)": temperature}
    for jour, temperature in enumerate(temperatures[ville], start=1)
]
selection = [m for m in mesures if m["Température (°C)"] >= minimum]

gauche, droite = st.columns(2)
gauche.metric("Relevés retenus", len(selection))
if selection:
    moyenne = sum(m["Température (°C)"] for m in selection) / len(selection)
    droite.metric("Température moyenne", f"{moyenne:.1f} °C")
else:
    droite.metric("Température moyenne", "—")
    st.info("Aucun relevé ne correspond à ce filtre.")

st.subheader("Relevés")
st.dataframe(selection, hide_index=True, width="stretch")

if len(selection) >= 2:
    st.subheader("Évolution des températures retenues")
    st.line_chart(selection, x="Jour", y="Température (°C)")
elif selection:
    st.info("Au moins deux relevés sont nécessaires pour tracer une courbe.")
