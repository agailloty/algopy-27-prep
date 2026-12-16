---
marp: true
theme: default
size: 16:9
paginate: true
style: |
  section {
    background: #f8fafc;
    color: #17233a;
    font-family: Arial, sans-serif;
    font-size: 27px;
    line-height: 1.2;
    padding: 32px 55px;
  }
  h1, h2 { color: #12355b; }
  h1 { font-size: 1.65em; }
  h2 { font-size: 1.2em; }
  strong { color: #075985; }
  code { font-size: 0.88em; }
  pre {
    background: #e8eef5;
    border-radius: 10px;
    padding: 10px 18px;
  }
  section.demo {
    justify-content: flex-start;
  }
  section.demo h2 { margin: 0 0 8px; }
  section.demo p { margin: 5px 0; }
  section.demo pre {
    margin: 7px 0;
    font-size: 0.82em;
  }
  section.demo img {
    display: block;
    margin: 0 auto;
    max-width: 1100px;
    max-height: 315px;
    object-fit: contain;
    border: 1px solid #d5dfeb;
    border-radius: 6px;
  }
  section.final {
    display: grid;
    grid-template-columns: 1.8fr 1fr;
    grid-template-rows: auto 1fr;
    column-gap: 18px;
    align-items: center;
    padding: 25px 35px;
  }
  section.final h2 {
    grid-column: 1 / -1;
    margin: 0 0 10px;
  }
  section.final pre, section.final marp-pre {
    min-width: 0;
    margin: 0;
    padding: 10px;
    font-size: 14.5px;
    line-height: 1.12;
  }
  section.final pre code, section.final marp-pre code { font-size: 1em; }
  section.final p { margin: 0; min-width: 0; }
  section.final img {
    display: block;
    width: 100%;
    height: auto;
    border: 1px solid #d5dfeb;
    border-radius: 6px;
  }
  section::after { color: #52657a; font-size: 0.55em; }
---

# Découvrir Streamlit

## Comment une interface se construit

Fil conducteur : un tableau de bord de **températures fictives**.

---

## Streamlit : du code à une interface

Streamlit permet de créer une interface web avec du code Python.

- Les instructions `st.…` ajoutent des éléments à la page.
- Certains éléments affichent des informations ; d'autres permettent de faire un choix.
- À chaque étape, le **nouveau code est en haut** et le résultat est en dessous.

Dans les exemples, `st` désigne Streamlit, déjà préparé pour la démonstration.

---

<!-- _class: demo -->

## 1 · Afficher un titre et un texte

`st.title()` crée le titre principal ; `st.write()` affiche la phrase.

```python
st.title("Station météo")
st.write("Explorez les températures de la semaine.")
```

![Résultat réel : titre Station météo et texte de présentation](./assets/streamlit/etape-01.png)

---

<!-- _class: demo -->

## 2 · Ajouter un choix dans la barre latérale

`selectbox()` affiche les villes et renvoie la ville choisie dans `ville`.

```python
ville = st.sidebar.selectbox("Ville", ["Paris", "Lyon", "Lille"])
st.write("Ville sélectionnée :", ville)
```

![Résultat réel : liste de villes à gauche et ville choisie dans la page](./assets/streamlit/etape-02.png)

---

## Que se passe-t-il quand on change la ville ?

1. L'utilisateur choisit une nouvelle valeur dans la liste.
2. Streamlit réexécute le script avec ce nouveau choix.
3. La variable `ville` contient la valeur choisie.
4. Les éléments qui dépendent de `ville` sont actualisés.

La première option, **Paris**, est sélectionnée sur les captures.

---

<!-- _class: demo -->

## 3 · Afficher les relevés

`mesures` est une liste de relevés pour la ville choisie. `st.dataframe()` l'affiche sous forme de tableau.

```python
st.subheader("Relevés")
st.dataframe(mesures, hide_index=True, width="stretch")
```

![Résultat réel : tableau des sept jours et de leurs températures](./assets/streamlit/etape-03.png)

---

## Que contient un relevé ?

Chaque relevé associe un **jour** à une **température**. Par exemple, les deux premiers relevés de Paris :

```python
mesures = [
    {"Jour": 1, "Température (°C)": 18},
    {"Jour": 2, "Température (°C)": 21},
    # Cinq autres relevés suivent.
]
```

Le tableau de l'étape 3 affiche les **sept** relevés de la ville sélectionnée.

---

<!-- _class: demo -->

## 4 · Filtrer avec un curseur

Le curseur renvoie le minimum choisi. La sélection conserve les relevés au moins égaux à cette valeur.

```python
minimum = st.sidebar.slider("Température minimale (°C)", 0, 30, 20)
selection = [m for m in mesures if m["Température (°C)"] >= minimum]
st.dataframe(selection, hide_index=True, width="stretch")
```

![Résultat réel : curseur réglé à 20 degrés et quatre relevés retenus](./assets/streamlit/etape-04.png)

---

<!-- _class: demo -->

## 5 · Résumer avec des indicateurs

`st.columns()` organise deux zones ; `metric()` affiche un libellé et une valeur.

```python
gauche, droite = st.columns(2)
gauche.metric("Relevés retenus", len(selection))
droite.metric("Température moyenne", f"{moyenne:.1f} °C")
```

![Résultat réel : quatre relevés retenus et température moyenne de 21,5 degrés](./assets/streamlit/etape-05.png)

---

## D'où viennent les indicateurs ?

- Le **nombre** est la taille de `selection`.
- La **moyenne** est calculée à partir des températures retenues seulement.
- Si aucun relevé ne correspond, l'application affiche un message et `—` à la place de la moyenne.

Pour Paris avec un minimum de 20 °C : quatre relevés, de moyenne **21,5 °C**.

---

<!-- _class: demo -->

## 6 · Ajouter une courbe

`st.line_chart()` utilise les jours sur l'axe horizontal et les températures sur l'axe vertical.

```python
if len(selection) >= 2:
    st.subheader("Évolution des températures retenues")
    st.line_chart(selection, x="Jour", y="Température (°C)")
```

![Détail réel du graphique construit à partir des relevés retenus](./assets/streamlit/etape-06-graphique.png)

---

<!-- _class: final -->

## L'interface complète

```python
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
```

![Résultat réel : les filtres, les indicateurs, le tableau et la courbe](./assets/streamlit/etape-06.png)

---

## Comment expliquer cette interface ?

1. **Entrées** : l'utilisateur choisit une ville et une température minimale.
2. **Traitement** : le programme conserve les relevés qui satisfont le filtre.
3. **Sorties** : la page affiche les indicateurs, le tableau et la courbe.
4. **Réaction** : si un choix change, Streamlit relance le script et actualise l'affichage.

La courbe relie les relevés retenus : elle ne montre pas les valeurs écartées.
