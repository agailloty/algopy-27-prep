# Exemple Streamlit : station météo

Ce projet possède son propre environnement `uv`, indépendant du projet à la
racine du dépôt. Les mesures sont fictives et ne nécessitent aucune connexion
à un service météo.

Depuis le dossier `cours/exemple-streamlit` :

```bash
uv sync
uv run streamlit run etape_01.py
```

Remplacez `etape_01.py` par `etape_02.py`, puis les autres fichiers jusqu'à
`etape_06.py`, pour retrouver la progression du
[diaporama](../decouvrir-streamlit.pdf). Chaque fichier est une application
complète, avec ses données fictives. Les diapositives montrent uniquement les
extraits utiles à la compréhension de l'interface : les fichiers complets
contiennent l'import technique nécessaire à Streamlit.

Arrêtez le serveur avec `Ctrl+C` dans le terminal. Pour vérifier l'application
finale et les interactions :

```bash
uv run python -m unittest discover -s tests
```