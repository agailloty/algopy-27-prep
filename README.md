# Cursus Python : les fondamentaux par la pratique

Ce dépôt regroupe 9 notebooks Jupyter progressifs (`TP0` à `TP8`) construits autour de **90 petits challenges**. Pour chaque challenge, on part d'un résultat attendu précis et on écrit le code Python permettant de l'obtenir.

## Démarrer

1. Ouvrez ce dossier dans VS Code (avec les extensions Python et Jupyter) ou lancez `jupyter notebook` depuis le terminal.
2. Consultez [MEMENTO.md](./MEMENTO.md) en cas de doute sur une syntaxe ou une méthode : ce fichier rassemble l'ensemble des notions du parcours.
3. Avancez dans l'ordre du `TP0` au `TP8`. Une première partie se fait en classe, la suite en autonomie à la maison.

## Support de cours

Les diaporamas sont écrits en Markdown avec Marp :

- [Introduction à l'algorithmie et à la programmation](./cours/introduction-algorithmie.md)
- [Comprendre Python : des instructions aux objets](./cours/comprendre-python.md), un cours progressif autour d'un fil conducteur
- [Les fondamentaux de Python](./cours/fondamentaux-python.md) : cours progressif en 7 modules (variables et `pathlib`, listes/tuples, ensembles/dictionnaires, conditions, boucles et sous-dossiers, fonctions/`csv`/`zipfile`, compréhensions et audit final) avec **28 travaux pratiques** sur le cas d'entreprise **VéloCité France** et références à la documentation officielle Python
- [Guide de l'enseignant — Les fondamentaux de Python](./cours/guide-enseignant-fondamentaux-python.md) : repères d'animation par module et corrigés Python complets des 28 travaux pratiques
- [Dossier de travail VéloCité France](./donnees/velocite_france/) (sous-dossiers d'agences, fichiers en vrac, logs et archive ZIP) et script de réinitialisation [`donnees/reinitialiser_velocite.py`](./donnees/reinitialiser_velocite.py)
- Découvrir Streamlit : [diaporama PDF avec captures intégrées](./cours/decouvrir-streamlit.pdf), [source Marp](./cours/decouvrir-streamlit.md) et [exemple exécutable](./cours/exemple-streamlit/)
- [Web scraping avec Python : de `requests` à `Playwright`](./cours/webscraping-requests-playwright.md) : cours progressif en 6 modules (HTTP et `requests`, HTML et `BeautifulSoup`, pagination et `Session`, limites de `requests` face au DOM dynamique, fonctionnement et interactions `Playwright`, interception réseau et Codegen) illustré sur [eco-indicators.netlify.app](https://eco-indicators.netlify.app/) (`indicators.csv`) avec travaux pratiques sur [fc26players.netlify.app](https://fc26players.netlify.app/) (dataset Kaggle FC 26)
- [Guide de l'enseignant — Web scraping (`requests` et `Playwright`)](./cours/guide-enseignant-webscraping-requests-playwright.md) : déploiement Netlify, lancement local, repères d'animation et corrigés Python complets
- Sites déployés sur Netlify (build automatique via `netlify.toml` dans `dist/`, pages HTML non versionnées) : [`sites/econ-indicators/`](./sites/econ-indicators/) ([eco-indicators.netlify.app](https://eco-indicators.netlify.app/)) et [`sites/fc26-players/`](./sites/fc26-players/) ([fc26players.netlify.app](https://fc26players.netlify.app/))
- [Découvrir le web scraping](./cours/decouvrir-webscraping.md) avec Requests, BeautifulSoup et une copie locale d'une page SoFIFA
- [Automatiser un navigateur avec Playwright](./cours/decouvrir-playwright.md), puis analyser les pages sauvegardées avec BeautifulSoup

Dans VS Code, ouvrez un de ces fichiers avec l'extension Marp, puis lancez **Marp: Open Preview** pour le visualiser ou **Marp: Export Slide Deck** pour l'exporter en PDF.

## Parcours (`TP0` à `TP8`)

| TP | Notebook | Challenges | Cadre conseillé | Notions abordées |
| :--- | :--- | :---: | :--- | :--- |
| **TP0** | [TP0_demarrage.ipynb](./TP0_demarrage.ipynb) | 6 | En classe | Prise en main de Jupyter, `print()`, commentaires, lecture d'erreurs |
| **TP1** | [TP1_variables_nombres_strings.ipynb](./TP1_variables_nombres_strings.ipynb) | 11 | En classe | Variables, nombres, chaînes de caractères, calcul d'usage disque |
| **TP2** | [TP2_listes_tuples.ipynb](./TP2_listes_tuples.ipynb) | 11 | En classe | Listes (accès, modifications, tri, copie), tuples et déballage |
| **TP3** | [TP3_sets_comparaison.ipynb](./TP3_sets_comparaison.ipynb) | 10 | Classe / Autonomie | Ensembles (`set`), opérations ensemblistes, comparaison `list` / `tuple` / `set` |
| **TP4** | [TP4_dictionnaires.ipynb](./TP4_dictionnaires.ipynb) | 10 | Autonomie | Dictionnaires, méthodes clés, fusion, structures imbriquées |
| **TP5** | [TP5_conditions_guard_clauses.ipynb](./TP5_conditions_guard_clauses.ipynb) | 10 | Autonomie | Logique booléenne, `if / elif / else`, *guard clauses* |
| **TP6** | [TP6_boucles_range.ipynb](./TP6_boucles_range.ipynb) | 11 | Autonomie | `range()`, boucles `for` et `while`, `break` et `continue` |
| **TP7** | [TP7_fonctions_docstrings.ipynb](./TP7_fonctions_docstrings.ipynb) | 11 | Autonomie | Fonctions, `return`, paramètres et arguments, *guard clauses*, *docstrings* |
| **TP8** | [TP8_comprehensions.ipynb](./TP8_comprehensions.ipynb) | 10 | Autonomie | *List*, *Set* et *Dict comprehensions*, synthèse finale |
