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
    font-size: 26px;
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
  section.capture { justify-content: flex-start; }
  section.capture h2 { margin: 0 0 12px; }
  section.capture p { margin: 8px 0; }
  section.capture img {
    display: block;
    margin: 0 auto;
    max-width: 1100px;
    max-height: 420px;
    object-fit: contain;
    border: 1px solid #d5dfeb;
    border-radius: 6px;
  }
  section.compact { font-size: 23px; }
  section.compact pre { font-size: 0.84em; line-height: 1.12; }
  section::after { color: #52657a; font-size: 0.55em; }
---

# Découvrir le web scraping

## De la page SoFIFA aux données Python

Récupérer du HTML avec **Requests**, puis cibler les joueurs avec **BeautifulSoup**.

---

<!-- _class: capture -->

## Notre point de départ : une page de joueurs

![Capture de la page SoFIFA : filtres à gauche et tableau des joueurs à droite](./assets/webscraping/sofifa-page.png)

Le navigateur affiche un tableau ; nous allons retrouver ses données dans le HTML.

---

<!-- _class: capture -->

## Que voit-on pour un joueur ?

![Capture de la première ligne : Raphinha, 29 ans, note 90 et potentiel 91](./assets/webscraping/sofifa-premier-joueur.png)

Pour cette ligne : **Raphinha**, 29 ans, note globale de 90 et potentiel de 91.

Ces valeurs sont celles de la capture, pas nécessairement celles du site aujourd'hui.

---

## Le chemin des données

1. Une **URL** identifie la page.
2. `requests` envoie une requête HTTP et reçoit une réponse.
3. La réponse peut contenir du **HTML**, le texte qui structure la page.
4. BeautifulSoup analyse ce HTML et retrouve les balises utiles.
5. Python transforme les résultats en dictionnaires et en nombres.

Le navigateur affiche la page ; notre programme, lui, exploite ses données.

---

## Une copie locale pour travailler hors ligne

Le fichier [sofifa-joueurs.html](./donnees-webscraping/sofifa-joueurs.html) accompagne ce cours.

- Il provient de la page SoFIFA partagée le **17 décembre 2026**, avec la sélection FC27 du 16 décembre 2026.
- Il contient le tableau affiché : **75 lignes de joueurs**.
- C'est une copie du **DOM du navigateur**, pas la réponse HTTP brute : scripts, formulaires, ressources externes et certains attributs ont été retirés.
- Les données et sélecteurs ci-après correspondent à cette copie figée, même si le site évolue.

Elle sert à analyser les données, pas à reproduire fidèlement l'apparence ou les fonctions du site.

---

## Préparer l'exécution

Dans un terminal ouvert **à la racine du dépôt**, avec [uv](./installer-python-avec-uv.md) :

```bash
uv run --no-project --with requests --with beautifulsoup4 python
```

Cette commande ouvre Python avec les deux bibliothèques. Pour quitter : `exit()`.

Pour exécuter un script enregistré à la racine du dépôt, remplacez `python` par `python mon_script.py` à la fin de la commande.

Le package s'appelle `beautifulsoup4`, mais on importe `bs4`.

---

## Récupérer le HTML avec Requests

Exemple de récupération d'une nouvelle page, **si le site autorise la requête** :

```python
from pathlib import Path
import requests

reponse = requests.get("https://sofifa.com/", timeout=10)
reponse.raise_for_status()
Path("sofifa-nouvelle-capture.html").write_bytes(reponse.content)
print("Code HTTP :", reponse.status_code)
```

`content` contient les octets reçus ; `write_bytes()` les conserve sans réencodage. Le fichier créé est distinct de la copie fournie.

---

## Comprendre la réponse HTTP

- `reponse.status_code` : le code HTTP ; `200` indique une réponse réussie.
- `reponse.content` : les octets du corps de la réponse.
- `reponse.text` : le corps décodé en texte selon l'encodage détecté par Requests.
- `raise_for_status()` signale les erreurs HTTP ; `timeout=10` limite l'attente réseau.

Une erreur réseau ou un **403** interrompt le script avant l'écriture. Ne contournez pas les protections : utilisez la copie locale pour la suite.

---

## Du HTML au tableau affiché

Une page HTML est organisée en **balises imbriquées** :

```html
<table>
  <tbody>
    <tr>
      <td>Une cellule de la ligne</td>
    </tr>
  </tbody>
</table>
```

`table` contient le tableau, `tbody` son corps, `tr` une ligne et `td` une cellule. Le navigateur interprète ces balises pour afficher les données.

---

<!-- _class: capture -->

## Dans le HTML : une ligne de joueur

![Vue d'un extrait HTML de la copie locale : table, tbody, tr et lien Raphinha imbriqués](./assets/webscraping/sofifa-html-ligne.png)

Extrait réindenté et raccourci : le lien `<a>` est dans la ligne `<tr>`.

---

## Comprendre la balise du nom

Dans la ligne de Raphinha, le HTML contient ce lien :

```html
<a href="/player/233419/raphael-dias-belloli/270012/">
  Raphinha
</a>
```

- `a` est une **balise de lien** ; son texte est le nom affiché.
- `href` est un **attribut** contenant l'adresse de la fiche.
- L'adresse commence par `/` : elle est relative à `https://sofifa.com/`.

La capture précédente montre aussi un autre attribut, `aria-expanded` : il ne nous est pas nécessaire ici.

---

<!-- _class: capture -->

## Dans le HTML : âge et note

![Vue de deux cellules HTML : âge 29 et note 90 avec une variation de plus 1](./assets/webscraping/sofifa-html-cellules.png)

`data-col="ae"` identifie l'âge ; `data-col="oa"` identifie la note globale.

---

## Pourquoi cibler la balise `em` ?

La cellule de la note contient **deux informations** :

```html
<td class="d2" data-col="oa">
  <em title="90">90</em>
  <div><span class="plus">+1</span></div>
</td>
```

Le texte de toute la cellule contient `90` **et** `+1`. Pour obtenir uniquement la note, nous ciblons la balise `em` à l'intérieur de cette cellule.

---

## Charger la copie avec BeautifulSoup

Dans la console Python ouverte à la racine du dépôt :

```python
from pathlib import Path
from bs4 import BeautifulSoup

fichier = Path("cours/donnees-webscraping/sofifa-joueurs.html")
html = fichier.read_bytes()
soup = BeautifulSoup(html, "html.parser")
print(soup.title.get_text(strip=True))  # FC27 - Joueurs | SoFIFA
```

`html.parser` est un parseur inclus dans Python. BeautifulSoup lit ici l'encodage indiqué dans la copie HTML et construit un arbre de balises.

---

## Sélectionner les lignes

Les exemples suivants réutilisent le `soup` créé précédemment.

```python
lignes = soup.select("table tbody tr")
print(len(lignes))  # 75

ligne = lignes[0]
```

Le sélecteur `table tbody tr` signifie : chercher les balises `tr` dans un `tbody` lui-même situé dans un `table`.

`select()` renvoie tous les résultats ; si aucun ne correspond, la liste est vide.

---

## Sélectionner le nom dans une ligne

```python
lien = ligne.select_one('a[href^="/player/"]')
if lien is not None:
    print(lien.get_text(strip=True))  # Raphinha
    print(lien.get("href"))  # /player/233419/...
```

- `a` cherche une balise de lien.
- `[href^="/player/"]` garde celles dont `href` **commence par** `/player/`.
- `select_one()` renvoie le premier résultat, ou `None`.

La recherche part de `ligne`, pas de tout le document : elle concerne donc ce joueur seulement.

---

## Sélectionner l'âge et la note

Toujours avec la première `ligne` :

```python
age = ligne.select_one('td[data-col="ae"]')
note = ligne.select_one('td[data-col="oa"] em')

if age is not None and note is not None:
    print(age.get_text(strip=True))   # 29
    print(note.get_text(strip=True))  # 90, sans le +1
```

`[data-col="ae"]` vérifie la valeur exacte d'un attribut. L'espace avant `em` indique que la note est **à l'intérieur** de la cellule.

---

## Transformer les valeurs

Le texte extrait est une chaîne. `int()` permet de faire des calculs :

```python
age_nombre = int(age.get_text(strip=True))
note_nombre = int(note.get_text(strip=True))
print(age_nombre + 1)    # 30
print(note_nombre >= 85) # True
```

À exécuter après avoir vérifié que `age` et `note` existent. Si le texte n'est pas un nombre valide, `int()` signale l'erreur.

---

## Reconstruire l'URL de la fiche

```python
from urllib.parse import urljoin

adresse = urljoin("https://sofifa.com/", lien["href"])
print(adresse)
```

Résultat pour la première ligne :

`https://sofifa.com/player/233419/raphael-dias-belloli/270012/`

`urljoin()` associe le chemin relatif à l'adresse du site. Ici aussi, vérifiez que le lien et son attribut `href` existent avant utilisation.

---

<!-- _class: compact -->

## Le script complet · 1/2

Copiez les deux parties **à la suite**, dans `extraire_sofifa.py` à la racine du dépôt.

```python
from pathlib import Path
from urllib.parse import urljoin
from bs4 import BeautifulSoup

fichier = Path("cours/donnees-webscraping/sofifa-joueurs.html")
soup = BeautifulSoup(fichier.read_bytes(), "html.parser")
lignes = soup.select("table tbody tr")
if not lignes:
    raise ValueError("Aucune ligne trouvée : vérifiez le fichier HTML.")

joueurs = []
for numero, ligne in enumerate(lignes, start=1):
    lien = ligne.select_one('a[href^="/player/"]')
    age = ligne.select_one('td[data-col="ae"]')
    note = ligne.select_one('td[data-col="oa"] em')
    potentiel = ligne.select_one('td[data-col="pt"] em')
```

Chaque recherche est limitée à la ligne du joueur courant.

---

<!-- _class: compact -->

## Le script complet · 2/2

Ajoutez ce code **à la suite**, en conservant l'indentation de la boucle :

```python
    if lien is None or age is None or note is None or potentiel is None:
        raise ValueError(f"Ligne {numero} : élément attendu manquant.")
    if not lien.get("href"):
        raise ValueError(f"Ligne {numero} : adresse du joueur manquante.")
    joueurs.append({
        "nom": lien.get_text(strip=True),
        "age": int(age.get_text(strip=True)),
        "note": int(note.get_text(strip=True)),
        "potentiel": int(potentiel.get_text(strip=True)),
        "url": urljoin("https://sofifa.com/", lien["href"]),
    })

print("Joueurs trouvés :", len(joueurs))
for joueur in joueurs[:3]:
    print(joueur)
```

Lancez `uv run --no-project --with beautifulsoup4 python extraire_sofifa.py`.

---

## Quel résultat attendre ?

Sur la copie fournie, le script trouve **75 joueurs**. Le premier dictionnaire contient :

```python
{
    "nom": "Raphinha",
    "age": 29,
    "note": 90,
    "potentiel": 91,
    "url": "https://sofifa.com/player/233419/raphael-dias-belloli/270012/",
}
```

Le script n'explore ni les autres pages ni les fiches individuelles.

---

## Limites et bonnes pratiques

- Vérifiez les conditions d'utilisation, `robots.txt` et les règles applicables ; préférez une API officielle lorsqu'elle existe.
- Limitez la fréquence et le volume des requêtes. Ne contournez pas les protections et ne collectez pas de données personnelles sans base légale adaptée.
- Les balises, les colonnes et les valeurs du site peuvent changer : vérifiez les résultats et gérez les éléments manquants.
- `requests` ne lance pas JavaScript : le HTML reçu peut différer du DOM affiché par le navigateur et de notre copie.
- Avant de partager une capture HTML, vérifiez qu'elle ne contient pas de données personnelles, de jetons ou de contenu dont la diffusion n'est pas autorisée.

---

## À vous de jouer

1. Affichez les noms des cinq premiers joueurs de la copie.
2. Affichez les joueurs ayant une note globale d'au moins 85.
3. Ajoutez la valeur de `td[data-col="vl"]` à chaque dictionnaire. Elle reste une chaîne, par exemple `€119.5M`.
4. Calculez la moyenne d'âge des joueurs extraits.

Pour aller plus loin : [documentation Requests](https://requests.readthedocs.io/) et [documentation Beautiful Soup](https://www.crummy.com/software/BeautifulSoup/bs4/doc/).
