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
    font-size: 22px;
    line-height: 1.35;
    padding: 34px 52px;
  }
  h1, h2, h3 {
    color: #12355b;
    margin-top: 0;
  }
  h1 { font-size: 1.8em; }
  h2 { font-size: 1.2em; margin-bottom: 12px; }
  h3 { font-size: 0.95em; margin-bottom: 7px; color: #075985; }
  p { margin: 7px 0; }
  strong { color: #075985; }
  code {
    font-size: 0.86em;
    background: #e8eef5;
    padding: 2px 6px;
    border-radius: 4px;
    color: #12355b;
  }
  pre {
    background: #eaf0f7;
    border: 1px solid #d5dfeb;
    border-radius: 8px;
    padding: 10px 14px;
    margin: 8px 0;
  }
  pre code {
    background: transparent;
    padding: 0;
    font-size: 0.8em;
    line-height: 1.32;
  }
  table {
    font-size: 0.77em;
    width: 100%;
    border-collapse: collapse;
    margin: 8px 0;
  }
  th {
    background: #12355b;
    color: #ffffff;
    text-align: left;
  }
  td, th {
    padding: 5px 8px;
    border: 1px solid #cbd5e1;
  }
  tbody tr:nth-child(even) { background: #edf4f8; }
  ol, ul { margin: 7px 0 7px 22px; padding: 0; }
  li { margin: 4px 0; }
  a { color: #08736e; text-decoration: none; }
  section::after {
    color: #52657a;
    font-size: 0.55em;
  }
  section.lead {
    display: flex;
    flex-direction: column;
    justify-content: center;
    background: #12355b;
    color: #ffffff;
  }
  section.lead h1, section.lead h2 { color: #ffffff; }
  section.lead h1 { font-size: 2.1em; margin-bottom: 10px; }
  section.lead p { font-size: 1.05em; color: #dbeafe; }
  section.lead code {
    background: rgba(255, 255, 255, 0.16);
    color: #ffffff;
  }
  section.split {
    display: grid;
    grid-template-columns: 1fr 1fr;
    grid-template-rows: auto 1fr;
    column-gap: 28px;
    align-items: start;
  }
  section.split h2 { grid-column: 1 / -1; }
  section.split > div { min-width: 0; }
  section.has-doc {
    font-size: 20.5px;
    padding: 30px 50px 54px;
  }
  section.cmd {
    font-size: 20px;
    padding: 28px 50px 54px;
  }
  section.split.cmd {
    grid-template-rows: auto auto 1fr;
  }
  .cmd-card {
    grid-column: 1 / -1;
    background: #eef4fb;
    border: 1px solid #cbd5e1;
    border-left: 5px solid #12355b;
    border-radius: 0 8px 8px 0;
    padding: 8px 14px;
    margin: 0 0 12px 0;
    font-size: 0.86em;
    line-height: 1.32;
  }
  .cmd-head {
    margin-bottom: 3px;
  }
  .cmd-tag {
    display: inline-block;
    background: #12355b;
    color: #ffffff;
    font-family: monospace;
    font-weight: bold;
    font-size: 0.9em;
    padding: 2px 8px;
    border-radius: 4px;
    margin-right: 8px;
  }
  .cmd-usage {
    color: #1e293b;
  }
  .doc-footer {
    position: absolute;
    bottom: 16px;
    left: 50px;
    right: 92px;
    font-size: 13.5px;
    line-height: 1.25;
    color: #475569;
    border-top: 1px solid #d5dfeb;
    padding-top: 5px;
  }
  section.compact { font-size: 19.5px; }
  section.cmd.compact, section.has-doc.compact { font-size: 18.8px; }
  section.practice { font-size: 20px; }
  section.practice h2 { color: #08736e; }
  section.practice strong { color: #08736e; }
  section.practice table { font-size: 0.76em; }
  section.practice td, section.practice th { padding: 5px 8px; }
  section.recap {
    background: #f1f6fb;
    font-size: 20.5px;
    padding-bottom: 54px;
  }
  section.recap.compact {
    font-size: 18.5px;
    padding: 26px 46px 52px;
  }
  section.recap.compact table {
    font-size: 0.71em;
    line-height: 1.24;
  }
  section.recap.compact td, section.recap.compact th {
    padding: 4px 7px;
  }
  .tip, .warn, .note {
    border-radius: 0 8px 8px 0;
    padding: 9px 13px;
    margin: 10px 0;
    font-size: 0.9em;
  }
  .tip {
    border-left: 4px solid #08736e;
    background: #eaf7f6;
    color: #12355b;
  }
  .warn {
    border-left: 4px solid #b45309;
    background: #fef6e7;
    color: #78350f;
  }
  .note {
    border-left: 4px solid #075985;
    background: #eaf3fb;
    color: #12355b;
  }
---

<!-- _class: lead -->

# Web scraping avec Python

## De `requests` et `BeautifulSoup` à `Playwright`

Collecter et analyser des données web en Python.

---

## Le parcours

| Module | Notions abordées | Bibliothèques utilisées |
| :--- | :--- | :--- |
| **1. HTTP et `requests`** | Requêtes `GET`, codes HTTP, en-têtes, `params`, réponses JSON, `robots.txt` | `requests`, `pathlib`, `json` |
| **2. HTML et `BeautifulSoup`** | Structure HTML, sélecteurs CSS, extraction de texte et d'attributs, URL absolues | `beautifulsoup4`, `urllib.parse`, `csv` |
| **3. Pagination et sessions** | Suivi de liens, `Session()`, temporisation, séparation collecte / analyse | `requests`, `beautifulsoup4`, `time` |
| **4. Limites de `requests` et DOM dynamique** | HTML brut vs DOM exécuté par JavaScript, diagnostic réseau, rôle de Playwright | `requests`, `playwright` (architecture) |
| **5. Fonctionnement de `Playwright`** | Cycle navigateur/contexte/page, *locators*, *auto-waiting*, `page.content()` | `playwright`, `beautifulsoup4` |
| **6. Interactions, réseau et Codegen** | `click()`, `fill()`, `select_option()`, interception `expect_response()`, `codegen` | `playwright`, `csv` |

---

<!-- _class: split has-doc -->

## Bibliothèque standard et paquets tiers

<div>

Ce cours combine deux types de bibliothèques Python :
- **La bibliothèque standard** (fournie avec Python, sans installation) : `pathlib`, `urllib.parse`, `json`, `csv`, `time`, `http.server`.
- **Des paquets tiers** (publiés sur **PyPI**, installés selon le projet) : `requests`, `beautifulsoup4` (importé sous `bs4`) et `playwright`.

Un **paquet tiers** est une bibliothèque écrite par la communauté ou un éditeur pour offrir une API plus directe que les outils bas niveau de la bibliothèque standard.

</div>

<div>

### Exécuter avec `uv` depuis la racine du dépôt

```bash
# Modules 1 à 4 (requests + beautifulsoup4)
uv run --no-project --with requests --with beautifulsoup4 python script.py

# Modules 5 et 6 (Playwright + navigateur Chromium)
uv run --no-project --with playwright python -m playwright install chromium
uv run --no-project --with playwright python script_pw.py
```

<div class="note">Les paquets tiers complètent la bibliothèque standard : on continue d'utiliser <code>pathlib</code>, <code>csv</code> et <code>urllib.parse</code> dans tous les scripts.</div>

</div>

<div class="doc-footer">Documentation officielle : <a href="https://docs.python.org/fr/3/library/index.html">Bibliothèque standard Python</a> · <a href="https://docs.python.org/fr/3/tutorial/venv.html">Environnements et paquets</a></div>

---

<!-- _class: split compact -->

## Mini-univers de cours et environnement des TP

<div>

### 1. Mini-univers des diapositives : L'Atelier du Coin
Les exemples de cours utilisent de courts extraits HTML vérifiables de tête :

```html
<article class="item" data-sku="P01">
  <h2><a href="/produit/pneu.html">Pneu route</a></h2>
  <span class="prix-barre">39,00 €</span>
  <span class="prix-actuel">34,00 €</span>
</article>
```

<div class="note">Chaque sélecteur CSS et chaque méthode est d'abord montré sur 3 à 5 lignes lisibles immédiatement.</div>

</div>

<div>

### 2. Site local des TP : CycleMarché
Pour éviter les blocages réseau (403, CAPTCHA) ou les changements d'interface, les TP interrogent un site local dans `donnees/cyclemarche_site/` :

```bash
python3 donnees/cyclemarche_site/lancer_serveur.py
```

Le serveur écoute sur **`http://127.0.0.1:8765`** (laissez ce terminal ouvert pendant les TP). Il sert :
- un catalogue statique paginé (`/catalogue.html`, 3 pages, 15 produits + fiches `/produit/...`) ;
- des endpoints JSON (`/api/catalogue.json`, `/api/produits`, `/export-partenaire`) ;
- une page dynamique JavaScript (`/offres-dynamiques.html`, 12 offres).

</div>

---

<!-- _class: compact -->

## Plan du site local CycleMarché (`http://127.0.0.1:8765`)

L'équipe veille tarifaire de **VéloCité France** souhaite collecter les prix, disponibilités et offres flash publiés sur **CycleMarché** et les comparer à son propre catalogue (`donnees/velocite_france/referentiel/catalogue.csv`).

| Chemin URL | Type de contenu | Usage dans les TP |
| :--- | :--- | :--- |
| `/robots.txt` et `/` | Texte / HTML statique | Vérifier les règles d'accès et les codes HTTP (`200`, `404`) |
| `/api/catalogue.json` et `/api/produits` | JSON (`params`) | Consommer directement une API JSON filtrée |
| `/export-partenaire` | JSON protégé par en-tête | Observer `403 Forbidden` puis envoyer `headers={"X-Partenaire": "velocite"}` |
| `/catalogue.html` (pages 1 à 3) | HTML statique paginé | Extraire 15 produits avec `BeautifulSoup` et suivre `a.suivant` |
| `/produit/<slug>.html` | 15 fiches HTML statiques | Récupérer poids et autonomie des VAE |
| `/offres-dynamiques.html` | HTML vide + JavaScript (`/assets/offres.js`) | Constater la limite de `requests`, puis piloter avec `Playwright` |

---

<!-- _class: lead -->

# 1. Protocole HTTP et bibliothèque `requests`

Envoyer des requêtes `GET`, inspecter les réponses et lire du JSON

---

<!-- _class: split cmd -->

## Comprendre un échange HTTP

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">HTTP GET / status_code</span> <strong>Intention :</strong> demander une ressource identifiée par son URL et vérifier le code de réponse du serveur.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>reponse = requests.get(url, timeout=10)</code> · <code>reponse.raise_for_status()</code></div>
</div>

<div>

Lorsqu'un script appelle `requests.get(url)`, il envoie une **requête HTTP** au serveur et reçoit un objet `Response` :

```python
import requests

reponse = requests.get("http://127.0.0.1:8765/", timeout=10)
print(reponse.status_code)              # 200
print(reponse.headers["Content-Type"])  # text/html
reponse.raise_for_status()              # lève HTTPError si >= 400
```

</div>

<div>

### Principaux codes de statut HTTP

| Famille | Code | Signification courante |
| :---: | :---: | :--- |
| `2xx` | `200` | Succès (ressource renvoyée) |
| `3xx` | `301` / `302` | Redirection vers une autre URL |
| `4xx` | `403` | Accès refusé (*Forbidden*) |
| `4xx` | `404` | Ressource introuvable (*Not Found*) |
| `4xx` | `429` | Trop de requêtes (*Too Many Requests*) |
| `5xx` | `500` / `503` | Erreur côté serveur |

<div class="warn"><strong>Toujours fixer <code>timeout</code> :</strong> sans <code>timeout=10</code>, une requête peut bloquer le script indéfiniment si un serveur ne répond pas.</div>

</div>

<div class="doc-footer">Documentation officielle : <a href="https://requests.readthedocs.io/en/latest/user/quickstart/">Requests — Quickstart</a> · <a href="https://developer.mozilla.org/fr/docs/Web/HTTP/Status">MDN — Codes de réponse HTTP</a></div>

---

<!-- _class: split cmd -->

## Lire le corps d'une réponse : `.content`, `.text` et `.json()`

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">.content / .text / .json()</span> <strong>Intention :</strong> récupérer les octets bruts, le texte décodé ou directement un objet Python si le serveur renvoie du JSON.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>Path("p.html").write_bytes(r.content)</code> · <code>donnees = r.json()</code></div>
</div>

<div>

```python
from pathlib import Path
import requests

# 1. Sauvegarder du HTML sans altérer l'encodage
r_html = requests.get("http://127.0.0.1:8765/catalogue.html", timeout=10)
r_html.raise_for_status()
Path("copie.html").write_bytes(r_html.content)

# 2. Décoder directement une réponse JSON
r_api = requests.get("http://127.0.0.1:8765/api/catalogue.json", timeout=10)
r_api.raise_for_status()
donnees = r_api.json()
print(donnees["site"], len(donnees["produits"]))
```

</div>

<div>

### Choisir la bonne propriété

| Propriété / Méthode | Type renvoyé | Quand l'utiliser ? |
| :--- | :---: | :--- |
| `r.content` | `bytes` | Sauvegarder un fichier (`write_bytes`) ou passer à `BeautifulSoup` |
| `r.text` | `str` | Lire du texte simple (`robots.txt`, script JS) |
| `r.json()` | `dict` / `list` | Réponse `application/json` (API) |

<div class="tip"><strong>Réflexe clé :</strong> si un site propose une API JSON autorisée, <code>r.json()</code> fournit directement des dictionnaires Python sans avoir à analyser de HTML.</div>

</div>

<div class="doc-footer">Documentation officielle : <a href="https://requests.readthedocs.io/en/latest/user/quickstart/">Requests — Contenu de réponse et JSON</a> · <a href="https://docs.python.org/fr/3/library/json.html">Python — Module json</a></div>

---

<!-- _class: split cmd -->

## Paramètres d'URL (`params`) et en-têtes (`headers`)

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">params / headers</span> <strong>Intention :</strong> transmettre proprement des paramètres de filtre dans l'URL et des métadonnées HTTP dans la requête.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>requests.get(url, params={"cle": "val"}, headers={"User-Agent": "..."}, timeout=10)</code></div>
</div>

<div>

### Paramètres de requête (`params`)
`requests` encode automatiquement les paramètres après `?` :

```python
r = requests.get(
    "http://127.0.0.1:8765/api/produits",
    params={"categorie": "VAE", "en_stock": "oui"},
    timeout=10,
)
print(r.url)
# http://127.0.0.1:8765/api/produits?categorie=VAE&en_stock=oui
```

</div>

<div>

### En-têtes HTTP (`headers`)
Les en-têtes identifient le client (`User-Agent`), le format attendu (`Accept`) ou un jeton partenaire autorisé :

```python
r = requests.get(
    "http://127.0.0.1:8765/export-partenaire",
    headers={
        "User-Agent": "VelociteVeille/1.0",
        "X-Partenaire": "velocite",
    },
    timeout=10,
)
```

<div class="note">Utiliser <code>params={...}</code> plutôt que de concaténer une chaîne évite les erreurs d'encodage sur les espaces, accents et symboles <code>&amp;</code>.</div>

</div>

<div class="doc-footer">Documentation officielle : <a href="https://requests.readthedocs.io/en/latest/user/quickstart/">Requests — Paramètres d'URL et en-têtes personnalisés</a></div>

---

<!-- _class: split cmd -->

## Gérer les erreurs réseau et vérifier `robots.txt`

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">RequestException / robots.txt</span> <strong>Intention :</strong> intercepter proprement les échecs HTTP ou réseau et respecter les règles publiées par le site.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>try: r.raise_for_status() except requests.RequestException as err: ...</code></div>
</div>

<div>

```python
import requests

try:
    r = requests.get("http://127.0.0.1:8765/inconnu", timeout=5)
    r.raise_for_status()
except requests.HTTPError as err:
    print("Erreur HTTP :", err.response.status_code)
except requests.RequestException as err:
    print("Erreur réseau :", err)
```

`requests.RequestException` est la classe mère de toutes les exceptions de Requests (`Timeout`, `ConnectionError`, `HTTPError`).

</div>

<div>

### Cadre légal et `robots.txt`
Avant toute collecte sur un site externe :
1. Lire **`/robots.txt`** (`Allow` / `Disallow`) et les **conditions d'utilisation (CGU)**.
2. Préférer une **API officielle** lorsqu'elle existe.
3. Limiter la fréquence des appels et **ne jamais contourner** un blocage (`403`), une authentification ou un CAPTCHA.
4. Respecter la protection des données personnelles (RGPD).

<div class="warn"><code>robots.txt</code> est une convention technique : il ne remplace pas la lecture des CGU ni le cadre légal applicable.</div>

</div>

<div class="doc-footer">Documentation officielle : <a href="https://requests.readthedocs.io/en/latest/api/">Requests — Exceptions</a> · <a href="https://docs.python.org/fr/3/library/urllib.robotparser.html">Python — urllib.robotparser</a></div>

---

<!-- _class: recap -->

## Module 1 : l'essentiel à retenir

1. **`requests.get(url, timeout=10)`** envoie une requête HTTP et renvoie un objet `Response` (`status_code`, `headers`, `url`).
2. **`raise_for_status()`** déclenche une `HTTPError` dès qu'un code `4xx` ou `5xx` est reçu ; interceptez les erreurs avec `requests.RequestException`.
3. **`.content`** (`bytes`) sert à sauvegarder du HTML brut (`write_bytes`), **`.text`** (`str`) au texte simple et **`.json()`** aux réponses d'API JSON.
4. **`params={...}`** construit proprement les paramètres d'URL et **`headers={...}`** transmet les en-têtes HTTP (`User-Agent`, en-têtes partenaire).

<div class="doc-footer">Documentation officielle : <a href="https://requests.readthedocs.io/en/latest/user/quickstart/">Requests — Quickstart</a> · <a href="https://requests.readthedocs.io/en/latest/api/">Requests — API</a></div>

---

<!-- _class: practice -->

## TP 1.1 : Contrôler les statuts HTTP et `robots.txt`

Assurez-vous que le serveur local tourne (`python3 donnees/cyclemarche_site/lancer_serveur.py`).

Écrivez un script qui interroge successivement trois chemins sur `http://127.0.0.1:8765` : `/robots.txt`, `/` et `/page-inexistante` (avec `timeout=5`). Pour chacun, affichez :
1. le `status_code` ;
2. la valeur de l'en-tête `Content-Type` ;
3. le résultat de `raise_for_status()` (`"OK"` ou `"HTTPError (<code>)"` capturée via `try / except`).

**Résultat attendu**

```text
/robots.txt        -> 200 | text/plain | OK
/                  -> 200 | text/html | OK
/page-inexistante  -> 404 | text/html;charset=utf-8 | HTTPError (404)
```

---

<!-- _class: practice -->

## TP 1.2 : Sauvegarder le HTML brut de `/catalogue.html`

1. Envoyez une requête `GET` vers `http://127.0.0.1:8765/catalogue.html` avec `timeout=5` et vérifiez le statut avec `raise_for_status()`.
2. Enregistrez les octets reçus (`reponse.content`) dans `donnees/velocite_france/exports/catalogue_p1.html` avec `write_bytes()`.
3. Affichez le code HTTP, l'en-tête `Content-Type` et le nombre d'octets enregistrés.

**Résultat attendu**

```text
Code HTTP : 200 | Type : text/html | Taille : 3560 octets
Fichier enregistré : donnees/velocite_france/exports/catalogue_p1.html
```

---

<!-- _class: practice -->

## TP 1.3 : Interroger l'API JSON avec `params`

Le serveur CycleMarché expose un endpoint `/api/produits` qui accepte les paramètres `categorie` et `en_stock`.

1. Appelez `http://127.0.0.1:8765/api/produits` en passant `params={"categorie": "VAE", "en_stock": "oui"}`.
2. Affichez l'URL construite automatiquement par Requests (`reponse.url`).
3. Décodez la réponse avec `.json()`, puis affichez la valeur de `total` et la liste des noms (`nom`) des produits renvoyés.

**Résultat attendu**

```text
URL : http://127.0.0.1:8765/api/produits?categorie=VAE&en_stock=oui
Total VAE en stock : 5
Modèles : ['VAE Urbain City 28', 'VAE Tout-Chemin Explorer', 'VAE Cargo Famille Longtail', 'VAE Pliant Metro Compact', 'VAE Sport Route Carbon']
```

---

<!-- _class: practice -->

## TP 1.4 : Observer un code `403` et envoyer un en-tête `headers`

L'endpoint `http://127.0.0.1:8765/export-partenaire` vérifie la présence de l'en-tête `X-Partenaire: velocite`.

1. Envoyez une première requête **sans** cet en-tête et affichez le code HTTP ainsi que le message JSON reçu.
2. Envoyez une seconde requête avec `headers={"X-Partenaire": "velocite"}` et affichez le code HTTP et le dictionnaire JSON retourné.

**Résultat attendu**

```text
Sans en-tête : 403 -> {'erreur': 'Accès refusé', 'detail': 'En-tête X-Partenaire requis pour accéder à cet export.'}
Avec en-tête : 200 -> {'partenaire': 'Velocite France', 'statut': 'autorise', 'nb_produits_catalogue': 15, 'nb_offres_flash': 12}
```

---

<!-- _class: lead -->

# 2. HTML, sélecteurs CSS et `BeautifulSoup`

Transformer une page HTML en données Python structurées

---

<!-- _class: split cmd -->

## Anatomie d'une page HTML et création d'un objet `BeautifulSoup`

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">BeautifulSoup(html, "html.parser")</span> <strong>Intention :</strong> transformer un texte HTML en arbre navigable de balises, de classes et d'attributs.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>from bs4 import BeautifulSoup</code> · <code>soup = BeautifulSoup(reponse.content, "html.parser")</code></div>
</div>

<div>

Une page HTML imbrique des **balises** portant des **attributs** (`class`, `id`, `href`, `data-*`) :

```html
<article class="item" data-sku="P01">
  <h2><a href="/produit/pneu.html">Pneu route</a></h2>
  <span class="prix-actuel">34,00 €</span>
</article>
```

```python
from bs4 import BeautifulSoup

soup = BeautifulSoup(html, "html.parser")
print(soup.title.get_text(strip=True))
```

</div>

<div>

### Éléments essentiels du HTML

| Élément HTML | Rôle | Exemple |
| :--- | :--- | :--- |
| Balise | Nature du bloc | `article`, `h2`, `a`, `span`, `tr`, `td` |
| `class="..."` | Catégorie partagée par plusieurs blocs | `class="prix-actuel"` |
| `id="..."` | Identifiant unique dans la page | `id="liste-offres"` |
| `href="..."` | Cible d'un lien `<a>` | `href="/produit/pneu.html"` |
| `data-*="..."` | Métadonnée structurée | `data-sku="P01"` |

<div class="note"><code>"html.parser"</code> est inclus dans la bibliothèque standard Python : aucune dépendance C supplémentaire n'est requise.</div>

</div>

<div class="doc-footer">Documentation officielle : <a href="https://www.crummy.com/software/BeautifulSoup/bs4/doc/">Documentation Beautiful Soup 4</a> · <a href="https://docs.python.org/fr/3/library/html.parser.html">Python — html.parser</a></div>

---

<!-- _class: split cmd -->

## Cibler des balises avec les sélecteurs CSS (`select` et `select_one`)

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">select() / select_one()</span> <strong>Intention :</strong> retrouver toutes les balises correspondant à un sélecteur CSS, ou uniquement la première.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>soup.select("article.produit")</code> (liste) · <code>bloc.select_one(".prix-actuel")</code> (balise ou <code>None</code>)</div>
</div>

<div>

```python
fiches = soup.select("article.item")   # liste de balises
premiere = fiches[0]

# Recherche limitée à l'intérieur de 'premiere' :
lien = premiere.select_one("h2 a")
prix = premiere.select_one(".prix-actuel")
promo = premiere.select_one(".badge-promo")  # None si absent !
```

Partir de `premiere.select_one(...)` au lieu de `soup.select_one(...)` garantit que les champs extraits appartiennent bien au **même produit**.

</div>

<div>

### Mémento des sélecteurs CSS utiles

| Sélecteur CSS | Ce qu'il cible |
| :--- | :--- |
| `article.produit` | Balise `<article>` ayant la classe `produit` |
| `#liste-offres` | Élément ayant `id="liste-offres"` |
| `h2 a` | Lien `<a>` situé à l'intérieur d'un `<h2>` |
| `td[data-spec="poids"]` | Cellule `<td>` avec attribut exact |
| `a[href^="/produit/"]` | Lien dont `href` commence par `/produit/` |

<div class="warn"><strong>Vérifiez toujours <code>None</code> :</strong> si <code>select_one()</code> ne trouve rien, appeler <code>.get_text()</code> sur <code>None</code> lève une <code>AttributeError</code>.</div>

</div>

<div class="doc-footer">Documentation officielle : <a href="https://www.crummy.com/software/BeautifulSoup/bs4/doc/#css-selectors">Beautiful Soup — Sélecteurs CSS</a> · <a href="https://developer.mozilla.org/fr/docs/Web/CSS/CSS_selectors">MDN — Sélecteurs CSS</a></div>

---

<!-- _class: split cmd -->

## Extraire le texte, les attributs et reconstruire les URL

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">get_text / .get / urljoin</span> <strong>Intention :</strong> récupérer un texte propre, lire un attribut HTML et transformer un lien relatif en URL absolue.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>el.get_text(strip=True)</code> · <code>el.get("data-sku")</code> · <code>urljoin(base_url, href)</code></div>
</div>

<div>

### Éviter le texte parasite des balises voisines

```html
<div class="prix-bloc">
  <span class="prix-barre">39,00 €</span>
  <span class="prix-actuel">34,00 €</span>
</div>
```

- `bloc.select_one(".prix-bloc").get_text(strip=True)` → `"39,00 €34,00 €"` (mélangé !)
- `bloc.select_one(".prix-actuel").get_text(strip=True)` → `"34,00 €"` (propre !)

</div>

<div>

### Nettoyer un prix et joindre une URL relative

```python
from urllib.parse import urljoin

def nettoyer_prix(texte):
    propre = texte.replace("€", "").replace(" ", "").replace(",", ".")
    return float(propre.strip())

print(nettoyer_prix("1 680,00 €"))  # 1680.0

href = lien.get("href")             # "/produit/pneu.html"
url_abs = urljoin("http://127.0.0.1:8765/", href)
# "http://127.0.0.1:8765/produit/pneu.html"
```

<div class="tip"><code>urllib.parse.urljoin()</code> gère automatiquement les barres obliques <code>/</code> entre le domaine et les chemins relatifs.</div>

</div>

<div class="doc-footer">Documentation officielle : <a href="https://www.crummy.com/software/BeautifulSoup/bs4/doc/#get-text">Beautiful Soup — get_text()</a> · <a href="https://docs.python.org/fr/3/library/urllib.parse.html#urllib.parse.urljoin">Python — urllib.parse.urljoin()</a></div>

---

<!-- _class: recap -->

## Module 2 : l'essentiel à retenir

1. **`BeautifulSoup(reponse.content, "html.parser")`** construit l'arbre HTML à partir des octets reçus.
2. **`select()`** renvoie une liste (éventuellement vide) ; **`select_one()`** renvoie la première balise trouvée ou **`None`**.
3. **Cibler finement** : recherchez à l'intérieur de chaque bloc (`fiche.select_one(".prix-actuel")`) pour éviter de mélanger un prix barré ou un badge promotionnel.
4. **Nettoyer et normaliser** : convertissez les chaînes numériques en `float`/`int`, testez `is not None` pour les champs optionnels et utilisez **`urljoin()`** pour les liens relatifs.

<div class="doc-footer">Documentation officielle : <a href="https://www.crummy.com/software/BeautifulSoup/bs4/doc/">Beautiful Soup 4</a> · <a href="https://docs.python.org/fr/3/library/urllib.parse.html">urllib.parse</a></div>

---

<!-- _class: practice -->

## TP 2.1 : Inspecter le DOM de `/catalogue.html`

À partir de `http://127.0.0.1:8765/catalogue.html` (ou de `exports/catalogue_p1.html` sauvegardé au TP 1.2) :
1. Créez l'objet `BeautifulSoup` avec `"html.parser"` et affichez le titre `<title>`.
2. Sélectionnez toutes les fiches `article.produit` et affichez leur nombre.
3. Sur la **première fiche** (`fiches[0]`), extrayez le nom (`h2 a`), la marque (`.marque`), le SKU (`data-sku`), la catégorie (`data-categorie`) et l'URL absolue de la fiche détaillée (`urljoin`).

**Résultat attendu**

```text
Titre : Catalogue — Page 1 | CycleMarché
Fiches trouvées : 5
1re fiche : VAE Urbain City 28 | CycleMarche | VAE-URB-01 | VAE
URL fiche : http://127.0.0.1:8765/produit/vae-urbain-city-28.html
```

---

<!-- _class: practice -->

## TP 2.2 : Extraire et convertir les prix actuels sans les prix barrés

Sur `/catalogue.html`, certains produits affichent un prix barré (`.prix-barre`) et un badge (`.badge-promo`) à côté du prix réel (`.prix-actuel`).

1. Écrivez une fonction `nettoyer_prix(texte)` qui retire `"€"`, les espaces (y compris `\xa0`), remplace `","` par `"."` et renvoie un `float`.
2. Parcourez les 5 fiches `article.produit` de la page 1 et affichez chaque couple `(nom, prix_ttc)` en ciblant uniquement `.prix-actuel`.

**Résultat attendu**

```text
VAE Urbain City 28         -> 1680.00 EUR
VAE Tout-Chemin Explorer   -> 2340.00 EUR
VAE Cargo Famille Longtail -> 3290.00 EUR
Casque Urbain LED          -> 72.00 EUR
Antivol U Haute Securite   -> 89.00 EUR
```

---

<!-- _class: practice -->

## TP 2.3 : Gérer les champs optionnels (`.badge-promo`, `.note-client`)

Tous les produits n'ont pas de promotion ni de note client (par exemple, `Casque Urbain LED` n'a pas de balise `.note-client`).

1. Pour chaque fiche de `/catalogue.html`, construisez un dictionnaire contenant `sku`, `nom`, `categorie`, `prix_ttc`, `stock`, `promo` (`str` ou `None`) et `note` (`float` ou `None`, extraite de `"Note : 4.6 / 5"`).
2. Comptez combien de produits ont une promotion active et combien ont une note affichée.

**Résultat attendu**

```text
Produits en promo : 3 / 5
Produits notés    : 4 / 5
Notes extraites   : [4.6, 4.8, 4.9, None, 4.5]
```

---

<!-- _class: practice compact -->

## TP 2.4 : Exporter la page 1 en CSV (`exports/veille_page1.csv`)

À partir de la liste de dictionnaires produite au TP 2.3, écrivez le fichier `donnees/velocite_france/exports/veille_page1.csv` (encodage UTF-8, séparateur `;`, `newline=""`) avec les colonnes `sku;nom;categorie;prix_ttc;stock;promo` (chaîne vide `""` si `promo` vaut `None`).

**Résultat attendu (`exports/veille_page1.csv`)**

```text
sku;nom;categorie;prix_ttc;stock;promo
VAE-URB-01;VAE Urbain City 28;VAE;1680.00;En stock;-8%
VAE-VTC-02;VAE Tout-Chemin Explorer;VAE;2340.00;En stock;
VAE-CARGO-01;VAE Cargo Famille Longtail;VAE;3290.00;En stock;-7%
ACC-CAS-01;Casque Urbain LED;Accessoire;72.00;En stock;
ACC-ANT-02;Antivol U Haute Securite;Accessoire;89.00;Rupture;-10%
```

---

<!-- _class: lead -->

# 3. Pagination, `requests.Session` et séparation collecte / analyse

Collecter plusieurs pages proprement, temporiser et croiser les données

---

<!-- _class: split cmd -->

## Réutiliser la connexion et les en-têtes avec `requests.Session()`

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">requests.Session()</span> <strong>Intention :</strong> partager les en-têtes par défaut, les cookies et la connexion TCP sur une série de requêtes.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>with requests.Session() as session:</code> · <code>session.headers.update({...})</code></div>
</div>

<div>

```python
import time
import requests

with requests.Session() as session:
    session.headers.update({"User-Agent": "VelociteVeille/1.0"})

    for chemin in ["/catalogue.html", "/catalogue-page-2.html"]:
        r = session.get(f"http://127.0.0.1:8765{chemin}", timeout=10)
        r.raise_for_status()
        print(chemin, r.status_code)
        time.sleep(0.2)   # pause entre deux appels
```

</div>

<div>

### Pourquoi utiliser `Session` et `time.sleep()` ?
- **En-têtes centralisés** : inutile de répéter `headers={...}` à chaque `get()`.
- **Performance propre** : réutilise la connexion réseau (*keep-alive*) et ferme les ressources en sortant du bloc `with`.
- **Temporisation (`time.sleep`)** : évite de surcharger un serveur distant en espaçant les requêtes (ex. 0,5 à 2 s sur un site externe).

<div class="tip"><strong>Architecture recommandée :</strong> séparez toujours l'étape <strong>1. Collecte</strong> (sauvegarde des pages HTML dans un dossier local) de l'étape <strong>2. Analyse</strong> (lecture hors-ligne avec <code>BeautifulSoup</code>).</div>

</div>

<div class="doc-footer">Documentation officielle : <a href="https://requests.readthedocs.io/en/latest/user/advanced/#session-objects">Requests — Objets Session</a> · <a href="https://docs.python.org/fr/3/library/time.html#time.sleep">Python — time.sleep()</a></div>

---

<!-- _class: split cmd -->

## Suivre une pagination HTML par lien (`while url:`)

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">while url: / a.suivant</span> <strong>Intention :</strong> parcourir toutes les pages d'une liste en suivant le lien « Suivant » plutôt qu'en devinant le nombre de pages.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>suiv = soup.select_one("a.suivant")</code> · <code>url = urljoin(url, suiv["href"]) if suiv else None</code></div>
</div>

<div>

```python
from pathlib import Path
from urllib.parse import urljoin
from bs4 import BeautifulSoup
import requests

url = "http://127.0.0.1:8765/catalogue.html"
page_num = 1
max_pages = 10  # garde-fou contre une boucle infinie

with requests.Session() as session:
    while url and page_num <= max_pages:
        r = session.get(url, timeout=10)
        r.raise_for_status()
        Path(f"page-{page_num:02d}.html").write_bytes(r.content)
        soup = BeautifulSoup(r.content, "html.parser")
        suiv = soup.select_one("a.suivant")
        url = urljoin(url, suiv["href"]) if suiv and suiv.get("href") else None
        page_num += 1
```

</div>

<div>

### Deux règles de sécurité sur une boucle de pagination
1. **Suivre le `href` réel** : sur la dernière page, le lien `a.suivant` disparaît (`suiv` vaut `None`), donc `url` devient `None` et la boucle s'arrête proprement.
2. **Toujours poser une borne `max_pages`** : si un site contient une boucle de redirection ou des milliers de pages, votre script s'arrête de façon contrôlée.

<div class="note">La pagination par liens HTML classiques (<code>&lt;a href="..."&gt;</code>) fonctionne intégralement avec <code>requests</code> : elle ne nécessite pas de navigateur.</div>

</div>

<div class="doc-footer">Documentation officielle : <a href="https://docs.python.org/fr/3/library/urllib.parse.html#urllib.parse.urljoin">urllib.parse.urljoin()</a> · <a href="https://www.crummy.com/software/BeautifulSoup/bs4/doc/">Beautiful Soup 4</a></div>

---

<!-- _class: recap -->

## Module 3 : l'essentiel à retenir

1. **`requests.Session()`** mutualise les en-têtes et les connexions TCP ; fermez-la automatiquement avec `with`.
2. **Séparer collecte et analyse** : enregistrez d'abord les pages HTML dans un dossier local, puis mettez au point vos sélecteurs `BeautifulSoup` hors-ligne sans relancer d'appels réseau.
3. **Pagination robuste** : suivez `a.suivant` via `urljoin()`, arrêtez-vous dès que le lien disparaît et ajoutez toujours un garde-fou `max_pages`.
4. **Navigation à deux niveaux** : une fois la liste collectée, on peut suivre certains liens `/produit/...` (avec `time.sleep()`) pour enrichir les données avec des champs détaillés.

<div class="doc-footer">Documentation officielle : <a href="https://requests.readthedocs.io/en/latest/user/advanced/">Requests — Usage avancé</a> · <a href="https://docs.python.org/fr/3/library/time.html">Python — time</a></div>

---

<!-- _class: practice -->

## TP 3.1 : Collecter les 3 pages du catalogue avec `Session`

1. Créez le dossier `donnees/velocite_france/exports/captures_cyclemarche/` (`mkdir(parents=True, exist_ok=True)`).
2. À l'aide de `requests.Session()` (avec en-tête `User-Agent: VelociteVeille/1.0`) et d'une boucle `while url:`, démarrez sur `http://127.0.0.1:8765/catalogue.html`, sauvegardez chaque page sous `page-01.html`, `page-02.html`, `page-03.html`, puis suivez le lien `a.suivant`.
3. Affichez la liste triée des fichiers HTML sauvegardés.

**Résultat attendu**

```text
Pages sauvegardées (3) : ['page-01.html', 'page-02.html', 'page-03.html']
```

---

<!-- _class: practice -->

## TP 3.2 : Analyser hors-ligne les 3 pages sauvegardées

Sans effectuer aucune nouvelle requête HTTP, parcourez `sorted(Path("donnees/velocite_france/exports/captures_cyclemarche").glob("page-*.html"))` avec `BeautifulSoup` :
1. Extrayez tous les produits (SKU, nom, catégorie, `prix_ttc`, `stock`, `href`).
2. Comptez le nombre total de produits, la répartition par catégorie et le nombre de produits `"En stock"` vs `"Rupture"`.

**Résultat attendu**

```text
Total produits : 15
Par catégorie  : {'VAE': 5, 'Accessoire': 5, 'Velo Classique': 3, 'Batterie & Charge': 2}
Disponibilité  : {'En stock': 12, 'Rupture': 3}
```

---

<!-- _class: practice -->

## TP 3.3 : Enrichir les 5 VAE depuis leurs fiches détaillées

Le poids et l'autonomie ne figurent pas dans la page liste, mais dans chaque fiche `/produit/<slug>.html` (`td[data-spec="poids"]` et `td[data-spec="autonomie"]`).

1. Filtrez les 5 produits de catégorie `"VAE"` obtenus au TP 3.2.
2. Avec `requests.Session()` et une pause `time.sleep(0.05)`, téléchargez chaque fiche détaillée et extrayez son poids (`float`, en kg) et son autonomie (`int`, en km).
3. Identifiez le VAE ayant la **plus grande autonomie** et le **plus léger**.

**Résultat attendu**

| Modèle VAE | Poids | Autonomie |
| :--- | ---: | ---: |
| VAE Urbain City 28 | 21.5 kg | 85 km |
| VAE Tout-Chemin Explorer | 23.0 kg | 110 km |
| VAE Cargo Famille Longtail | 31.2 kg | 95 km |
| VAE Pliant Metro Compact | 17.8 kg | 65 km |
| **VAE Sport Route Carbon** *(plus léger & meilleure autonomie)* | **15.4 kg** | **120 km** |

---

<!-- _class: practice compact -->

## TP 3.4 : Comparer les prix CycleMarché au catalogue VéloCité France

Croisez les 15 produits collectés sur CycleMarché avec `donnees/velocite_france/referentiel/catalogue.csv` (dont le prix TTC vaut `round(prix_ht * 1.20, 2)`).

1. Pour chaque SKU présent dans les deux catalogues, calculez `ecart = round(prix_cyclemarche - prix_velocite, 2)` (positif si VéloCité est moins cher, négatif si CycleMarché est moins cher).
2. Affichez le nombre de SKU communs, le nombre de références où VéloCité est moins cher, le nombre où CycleMarché est moins cher, et les 2 écarts les plus marqués.

**Résultat attendu**

```text
SKU communs : 12 | VéloCité moins cher : 5 | CycleMarché moins cher : 7
Plus gros avantage VéloCité    : VAE-VTC-02 (2268.00 € vs 2340.00 €, écart +72.00 €)
Plus gros avantage CycleMarché : VAE-CARGO-01 (3420.00 € vs 3290.00 €, écart -130.00 €)
```

---

<!-- _class: lead -->

# 4. Limites de `requests` et passage au DOM dynamique

Comprendre quand `requests` ne suffit plus et pourquoi utiliser `Playwright`

---

<!-- _class: split has-doc -->

## HTML brut (`requests`) vs DOM exécuté (navigateur)

<div>

### Ce que reçoit `requests.get(url)`
`requests` est un **client HTTP**, pas un navigateur :
- il télécharge le texte HTML initial renvoyé par le serveur ;
- il **n'exécute pas JavaScript** ;
- il ne déclenche ni les appels `fetch()` du navigateur, ni les clics, ni les filtres d'interface.

Si une page charge ses données via JavaScript après ouverture (*Client-Side Rendering*), `requests` ne voit qu'un **squelette vide** :

```html
<section id="liste-offres">
  <p class="chargement">Chargement des offres en cours...</p>
</section>
<script src="/assets/offres.js"></script>
```

</div>

<div>

### Ce que construit un navigateur : le DOM
Un navigateur web exécute la chaîne complète :
```text
1. Requête HTTP GET  → HTML initial + scripts .js
2. Moteur JavaScript → exécute offres.js → fetch("/api/offres.json")
3. Mise à jour DOM   → crée <article class="offre-card">...</article>
4. Interactions      → clics, saisie, filtres modifient le DOM en direct
```

<div class="warn"><strong>Piège classique :</strong> recevoir un code <code>200 OK</code> avec <code>requests</code> ne garantit pas que les données visibles à l'écran sont présentes dans <code>reponse.text</code>.</div>

</div>

<div class="doc-footer">Documentation officielle : <a href="https://developer.mozilla.org/fr/docs/Web/API/Document_Object_Model">MDN — Le modèle objet de document (DOM)</a></div>

---

<!-- _class: split has-doc -->

## Le bon réflexe avant de lancer un navigateur

<div>

Avant de passer à Playwright, posez toujours deux vérifications rapides dans les **Outils de développement** du navigateur (touche `F12`) :

1. **Comparer le source initial (`Ctrl+U`) et l'onglet Éléments** : les données sont-elles déjà dans le HTML initial ? Si oui, `requests` + `BeautifulSoup` suffisent.
2. **Inspecter l'onglet Réseau (`Fetch/XHR`)** : le script JavaScript charge-t-il un fichier JSON public et autorisé ? Si oui, `requests.get(url_api).json()` reste beaucoup plus rapide et léger qu'un navigateur !

</div>

<div>

### Quand un navigateur piloté devient vraiment nécessaire
- Les données sont assemblées ou déchiffrées côté client par JavaScript.
- L'accès aux résultats impose des **interactions d'interface** (cliquer sur *« Charger plus »*, remplir un champ de recherche, sélectionner des filtres combinés, déclencher un défilement).
- On souhaite capturer le **rendu visuel** (capture d'écran) ou observer l'ensemble des requêtes déclenchées par le navigateur.

<div class="tip"><strong>Principe d'économie :</strong> utilisez toujours l'outil le plus simple qui répond au besoin (<code>requests</code> JSON → <code>requests</code> + <code>BeautifulSoup</code> → <code>Playwright</code>).</div>

</div>

<div class="doc-footer">Documentation officielle : <a href="https://playwright.dev/python/docs/intro">Playwright Python — Introduction</a></div>

---

<!-- _class: split has-doc -->

## Qu'est-ce que Playwright et comment fonctionne-t-il ?

<div>

**Playwright** est un projet open source développé par Microsoft (initialement conçu pour les tests web de bout en bout) qui pilote de vrais navigateurs en Python, TypeScript, Java ou .NET.

- **Trois moteurs supportés** par une même API : **Chromium**, **Firefox** et **WebKit**.
- **Mode *headless* ou visible** : exécution sans fenêtre (`headless=True`, rapide pour un script) ou avec fenêtre affichée (`headless=False`, idéal pour observer et déboguer).
- **API synchrone (`sync_playwright`)** : s'intègre directement dans un script Python classique.

</div>

<div>

### Architecture interne de Playwright

```text
Script Python (playwright.sync_api)
        │  commandes (goto, click, fill, content)
        ▼
Serveur Playwright (protocole persistant WebSocket / DevTools)
        │  pilotage natif du moteur
        ▼
Navigateur (Chromium / Firefox / WebKit)
  ├── BrowserContext (session isolée : cookies, cache, langue)
  └── Page (onglet : exécute le JS, maintient le DOM)
```

<div class="note">Contrairement à <code>requests</code> qui envoie une requête isolée, Playwright maintient un canal persistant avec le navigateur et réagit en temps réel aux événements du DOM et du réseau.</div>

</div>

<div class="doc-footer">Documentation officielle : <a href="https://playwright.dev/python/docs/library">Playwright Python — Library</a> · <a href="https://playwright.dev/python/docs/browsers">Navigateurs supportés</a></div>

---

<!-- _class: recap -->

## Module 4 : l'essentiel à retenir

1. **`requests` n'exécute pas JavaScript** : sur une page dynamique, il reçoit un `200 OK` mais un conteneur HTML vide.
2. **Diagnostic avant choix d'outil** : comparez le HTML brut au DOM du navigateur et vérifiez dans l'onglet Réseau s'il existe un endpoint JSON autorisé.
3. **Architecture Playwright** : votre script Python pilote un vrai navigateur (Chromium, Firefox ou WebKit) via un protocole persistant, avec isolation par `BrowserContext` et onglets `Page`.

<div class="doc-footer">Documentation officielle : <a href="https://playwright.dev/python/docs/intro">Playwright — Introduction</a> · <a href="https://developer.mozilla.org/fr/docs/Web/API/Document_Object_Model">MDN — DOM</a></div>

---

<!-- _class: practice -->

## TP 4.1 : Constater la limite de `requests` sur `/offres-dynamiques.html`

1. Interrogez `http://127.0.0.1:8765/offres-dynamiques.html` avec `requests.get()` et analysez la réponse avec `BeautifulSoup`.
2. Affichez :
   - le `status_code` ;
   - le nombre d'éléments trouvés par `soup.select(".offre-card")` ;
   - le texte présent dans `#liste-offres` ;
   - les attributs `src` des balises `<script src="...">` de la page.

**Résultat attendu**

```text
Code HTTP : 200
Cartes .offre-card trouvées par requests : 0
Contenu de #liste-offres : Chargement des offres en cours...
Scripts chargés : ['/assets/offres.js']
```

---

<!-- _class: practice -->

## TP 4.2 : Inspecter le script JS pour identifier la source des données

Avant de sortir Playwright, appliquez le réflexe d'investigation réseau/source :
1. Téléchargez `http://127.0.0.1:8765/assets/offres.js` avec `requests.get()` et vérifiez s'il contient un appel `fetch("/api/offres.json")`.
2. Interrogez directement `http://127.0.0.1:8765/api/offres.json` avec `requests.get(...).json()`.
3. Affichez le nombre d'offres renvoyées par l'API et le titre de la première offre.

**Résultat attendu**

```text
Appel fetch('/api/offres.json') détecté : True
Nombre d'offres dans l'API : 12
Première offre : OF-01 — Pack VAE Urbain City + Casque LED (1699.00 EUR)
```

---

<!-- _class: practice -->

## TP 4.3 : Choisir le bon outil selon la situation

Pour chacune des quatre situations ci-dessous sur CycleMarché, indiquez l'outil le plus approprié parmi : **`requests` + `.json()`**, **`requests` + `BeautifulSoup`**, ou **`Playwright`** (et justifiez en une phrase) :

| Situation | Outil recommandé |
| :--- | :--- |
| 1. Récupérer les 5 VAE en stock via `/api/produits?categorie=VAE&en_stock=oui` | `requests` + `.json()` |
| 2. Extraire les 15 fiches produits des 3 pages statiques `/catalogue.html` | `requests` + `BeautifulSoup` |
| 3. Cliquer sur « Charger plus d'offres », filtrer l'interface et prendre une capture d'écran | `Playwright` |
| 4. Extraire des données déjà sauvegardées dans 3 fichiers `.html` locaux | `BeautifulSoup` (hors-ligne) |

---

<!-- _class: lead -->

# 5. Fonctionnement et prise en main de `Playwright`

Cycle de vie du navigateur, *locators*, *auto-waiting* et sauvegarde du DOM

---

<!-- _class: split cmd -->

## Cycle de vie : `sync_playwright`, navigateur, contexte et page

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">sync_playwright()</span> <strong>Intention :</strong> démarrer un navigateur isolé, charger une page web avec son JavaScript et libérer proprement les ressources.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>with sync_playwright() as p:</code> → <code>launch()</code> → <code>new_context()</code> → <code>new_page()</code> → <code>goto()</code></div>
</div>

<div>

```python
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    context = browser.new_context(locale="fr-FR")
    page = context.new_page()

    reponse = page.goto(
        "http://127.0.0.1:8765/offres-dynamiques.html",
        wait_until="domcontentloaded",
        timeout=15_000,
    )
    print("Statut :", reponse.status, "| Titre :", page.title())
    browser.close()
```

</div>

<div>

### Les trois niveaux d'objets
1. **`Browser`** : le processus Chromium lancé (`headless=False` pour voir la fenêtre, `True` pour l'exécuter en arrière-plan).
2. **`BrowserContext`** : un profil vierge et isolé (cookies, `locale="fr-FR"`, taille d'écran `viewport`).
3. **`Page`** : un onglet dans lequel on navigue (`goto()`), on lit le DOM (`content()`) et on interagit.

<div class="note">Les délais (<code>timeout</code>) de Playwright sont exprimés en <strong>millisecondes</strong> (<code>10_000</code> = 10 secondes), contrairement à <code>requests</code> qui utilise des secondes.</div>

</div>

<div class="doc-footer">Documentation officielle : <a href="https://playwright.dev/python/docs/library">Playwright — Library</a> · <a href="https://playwright.dev/python/docs/api/class-page">Classe Page</a></div>

---

<!-- _class: split cmd -->

## Locators et mécanisme d'*auto-waiting*

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">Locator / wait_for()</span> <strong>Intention :</strong> décrire comment retrouver un élément dans le DOM et attendre automatiquement qu'il apparaisse.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>page.get_by_role(...)</code> · <code>page.get_by_label(...)</code> · <code>page.locator(".offre-card")</code> · <code>.wait_for(state="visible")</code></div>
</div>

<div>

Un **Locator** n'est pas une balise figée : c'est une **recette de recherche** réévaluée au moment de l'action. Avant d'agir (`click`, `fill`), Playwright vérifie automatiquement (*actionability*) que l'élément est :
- présent dans le DOM ;
- visible à l'écran ;
- stable (pas en cours d'animation) ;
- actif (non `disabled`).

```python
cartes = page.locator(".offre-card")
cartes.first.wait_for(state="visible", timeout=10_000)
print("Cartes visibles :", cartes.count())
```

</div>

<div>

### Méthodes de ciblage recommandées

| Méthode | Quand l'utiliser ? |
| :--- | :--- |
| `page.get_by_role("button", name="...")` | Boutons, liens, titres (accessible et robuste) |
| `page.get_by_label("Catégorie")` | Champs de formulaire associés à un `<label>` |
| `page.get_by_text("...")` | Repérer un texte précis affiché |
| `page.locator(".offre-card")` | Sélecteur CSS pour des listes de cartes/lignes |

<div class="warn"><strong>Évitez <code>time.sleep()</code> dans Playwright :</strong> attendez toujours un état réel du DOM avec <code>wait_for(state="visible")</code> (plus rapide et bien plus fiable).</div>

</div>

<div class="doc-footer">Documentation officielle : <a href="https://playwright.dev/python/docs/locators">Playwright — Locators</a> · <a href="https://playwright.dev/python/docs/actionability">Playwright — Auto-waiting et actionability</a></div>

---

<!-- _class: split cmd -->

## Lire le DOM rendu, sauvegarder le HTML et capturer l'écran

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">page.content() / screenshot()</span> <strong>Intention :</strong> récupérer le HTML complet après exécution du JavaScript ou lire directement des textes via les locators.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>html = page.content()</code> · <code>loc.inner_text()</code> · <code>loc.get_attribute("data-id")</code> · <code>page.screenshot(path=...)</code></div>
</div>

<div>

### 1. Lire directement avec les Locators
```python
cartes = page.locator(".offre-card")
cartes.first.wait_for(state="visible", timeout=10_000)

for i in range(cartes.count()):
    carte = cartes.nth(i)
    titre = carte.locator("h3").inner_text()
    prix = carte.locator(".prix-actuel").inner_text()
    print(titre, "->", prix)
```

</div>

<div>

### 2. Sauvegarder le DOM pour `BeautifulSoup`
```python
from pathlib import Path

html_rendu = page.content()
Path("offres_rendues.html").write_text(html_rendu, encoding="utf-8")

# Capture visuelle pour vérifier ce que voit le navigateur
page.screenshot(path="offres_page.png", full_page=True)
```

<div class="tip"><strong>Combinaison gagnante :</strong> <code>Playwright</code> collecte et enregistre <code>page.content()</code> après rendu JS, puis <code>BeautifulSoup</code> analyse le fichier localement autant de fois que nécessaire.</div>

</div>

<div class="doc-footer">Documentation officielle : <a href="https://playwright.dev/python/docs/api/class-page#page-content">Page.content()</a> · <a href="https://playwright.dev/python/docs/screenshots">Playwright — Screenshots</a></div>

---

<!-- _class: recap -->

## Module 5 : l'essentiel à retenir

1. **Hiérarchie Playwright** : `sync_playwright()` → `browser = p.chromium.launch()` → `context = browser.new_context()` → `page = context.new_page()`.
2. **Locators dynamiques** : privilégiez `get_by_role()`, `get_by_label()` pour les contrôles d'interface et `locator("css")` pour les listes d'éléments.
3. **Auto-attente** : utilisez `locator.first.wait_for(state="visible")` pour attendre que JavaScript ait injecté les éléments dans le DOM avant de compter ou de sauvegarder.
4. **Pont vers `BeautifulSoup`** : `page.content()` exporte le DOM courant (après JS) dans un fichier HTML local réanalysable hors-ligne.

<div class="doc-footer">Documentation officielle : <a href="https://playwright.dev/python/docs/locators">Locators</a> · <a href="https://playwright.dev/python/docs/actionability">Auto-waiting</a> · <a href="https://playwright.dev/python/docs/screenshots">Screenshots</a></div>

---

<!-- _class: practice -->

## TP 5.1 : Capturer le DOM rendu de `/offres-dynamiques.html`

Rappel : au TP 4.1, `requests` trouvait **`0`** carte `.offre-card` sur cette page.

Écrivez un script Playwright (`uv run --no-project --with playwright python ...`) qui :
1. Ouvre `http://127.0.0.1:8765/offres-dynamiques.html` dans Chromium (`headless=True`).
2. Attend l'apparition des cartes avec `page.locator(".offre-card").first.wait_for(state="visible", timeout=10_000)`.
3. Affiche le nombre de cartes visibles (`count()`) et le texte de `#compteur-offres`.
4. Sauvegarde `page.content()` dans `donnees/velocite_france/exports/offres_rendues.html`.

**Résultat attendu**

```text
Cartes .offre-card visibles : 6
Compteur : 6 offre(s) affichée(s) sur 12
DOM sauvegardé : donnees/velocite_france/exports/offres_rendues.html
```

---

<!-- _class: practice -->

## TP 5.2 : Extraire via les `Locator` et prendre une capture d'écran

Dans le même script Playwright (après l'attente de `.offre-card`) :
1. Parcourez les `cartes.count()` cartes avec `cartes.nth(i)`.
2. Pour chaque carte, lisez l'attribut `data-id` (`get_attribute("data-id")`), le titre (`locator("h3").inner_text()`) et le prix (`locator(".prix-actuel").inner_text()`).
3. Enregistrez une capture d'écran complète dans `donnees/velocite_france/exports/offres_page.png` (`full_page=True`).

**Résultat attendu**

```text
OF-01 | Pack VAE Urbain City + Casque LED      | 1699,00 €
OF-02 | VAE Cargo Famille Edition Printemps    | 3150,00 €
OF-03 | Lot 2 Sacoches Etanches 20L            | 115,00 €
OF-04 | Batterie 500Wh + Chargeur Rapide       | 640,00 €
OF-05 | Velo Gravel Aventure Destockage        | 1090,00 €
OF-06 | Antivol U + Cable Acier                | 95,00 €
```

---

<!-- _class: practice -->

## TP 5.3 : Analyser hors-ligne `exports/offres_rendues.html` avec `BeautifulSoup`

Sans relancer de navigateur, écrivez un script `BeautifulSoup` qui lit `donnees/velocite_france/exports/offres_rendues.html` :
1. Sélectionnez toutes les cartes `.offre-card`.
2. Extrayez les prix `.prix-actuel` convertis en `float` grâce à votre fonction `nettoyer_prix()`.
3. Affichez le nombre d'offres trouvées dans le fichier local, le prix minimum, le prix maximum et la moyenne arrondie à 2 décimales.

**Résultat attendu**

```text
Offres analysées hors-ligne : 6
Prix min : 95.00 EUR | Prix max : 3150.00 EUR | Moyenne : 1131.50 EUR
```

---

<!-- _class: lead -->

# 6. Interactions, interception réseau et Codegen

Piloter des filtres, observer les réponses JSON et découvrir `playwright codegen`

---

<!-- _class: split cmd -->

## Piloter les interactions utilisateur (`click`, `fill`, `select_option`)

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">click / fill / select_option</span> <strong>Intention :</strong> reproduire des actions utilisateur (cliquer « Charger plus », remplir une recherche, choisir dans un menu).</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>btn.click()</code> · <code>champ.fill("Lyon")</code> · <code>select.select_option("VAE")</code> · <code>btn.is_disabled()</code></div>
</div>

<div>

```python
# 1. Pagination dynamique par bouton "Charger plus"
btn = page.get_by_role("button", name="Charger plus d'offres")
while btn.is_visible() and not btn.is_disabled():
    btn.click()

# 2. Filtrer avec un <select> et un <input>
page.get_by_label("Catégorie").select_option("VAE")
page.get_by_label("Rechercher un modèle").fill("Lyon")
```

</div>

<div>

### Différence entre `fill()` et `press_sequentially()`
- **`fill("texte")`** efface le champ existant, insère la valeur d'un coup et déclenche l'événement `input` (recommandé dans 95 % des cas).
- **`press_sequentially("texte")`** simule la frappe caractère par caractère (utile uniquement pour certains champs d'autocomplétion sensibles à chaque touche).

<div class="tip"><strong>Bon réflexe :</strong> vérifier <code>not btn.is_disabled()</code> dans une boucle de chargement progressif évite de cliquer sur un bouton grisé en fin de liste.</div>

</div>

<div class="doc-footer">Documentation officielle : <a href="https://playwright.dev/python/docs/input">Playwright — Actions et saisies (Input)</a></div>

---

<!-- _class: split cmd -->

## Intercepter les réponses réseau (`expect_response`)

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">page.expect_response()</span> <strong>Intention :</strong> capturer directement une réponse JSON déclenchée par le navigateur sans avoir à analyser le HTML généré.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>with page.expect_response("**/api/offres.json") as info: page.goto(url)</code> · <code>info.value.json()</code></div>
</div>

<div>

Lorsqu'une page dynamique appelle une API en arrière-plan, Playwright peut écouter cette réponse précise pendant le chargement :

```python
with page.expect_response("**/api/offres.json") as rep_info:
    page.goto("http://127.0.0.1:8765/offres-dynamiques.html")

reponse_api = rep_info.value
print("Statut API :", reponse_api.status)
donnees = reponse_api.json()
print("Offres reçues :", len(donnees["offres"]))
```

</div>

<div>

### Pourquoi l'interception réseau est si utile ?
- On récupère le **JSON structuré** (types numériques intacts, identifiants propres) au lieu de nettoyer du HTML formaté.
- Cela fonctionne même lorsque la page exige une session navigateur, des cookies ou un clic préalable pour déclencher l'appel API.
- On peut aussi observer tout le trafic avec `page.on("response", callback)`.

<div class="note">Placez toujours l'action déclencheuse (<code>page.goto</code> ou <code>btn.click</code>) <strong>à l'intérieur</strong> du bloc <code>with page.expect_response(...)</code>.</div>

</div>

<div class="doc-footer">Documentation officielle : <a href="https://playwright.dev/python/docs/network">Playwright — Network</a> · <a href="https://playwright.dev/python/docs/api/class-page#page-expect-response">Page.expect_response()</a></div>

---

<!-- _class: split cmd -->

## Générer des locators avec `playwright codegen`

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">playwright codegen</span> <strong>Intention :</strong> enregistrer des actions dans un navigateur et observer les locators Python proposés par l'inspecteur.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>uv run --no-project --with playwright python -m playwright codegen --target python http://127.0.0.1:8765/offres-dynamiques.html</code></div>
</div>

<div>

La commande ouvre deux fenêtres :
1. **Un navigateur Chromium** dans lequel vous cliquez, saisissez et filtrez normalement.
2. **L'inspecteur Playwright** qui traduit en direct vos actions en code Python (`get_by_role`, `get_by_label`, `click`, `fill`, `select_option`).

</div>

<div>

### Ce que fait Codegen — et ce qu'il ne fait pas
- **Utile pour** : découvrir rapidement le bon `Locator` accessible sur une interface complexe.
- **Insuffisant seul pour** : extraire les données, gérer les boucles, traiter les erreurs, vérifier `status`, séparer collecte/analyse ou exporter en CSV.

<div class="warn"><strong>Toujours relire le code généré :</strong> Codegen enregistre un parcours ponctuel ; c'est à vous d'ajouter les attentes explicites, les garde-fous et le nettoyage des données.</div>

</div>

<div class="doc-footer">Documentation officielle : <a href="https://playwright.dev/python/docs/codegen">Playwright — Test Generator (Codegen)</a></div>

---

<!-- _class: has-doc compact -->

## Synthèse comparative : `requests` vs `BeautifulSoup` vs `Playwright`

| Critère | `requests` seul (JSON) | `requests` + `BeautifulSoup` | `Playwright` (+ `BeautifulSoup`) |
| :--- | :--- | :--- | :--- |
| **Type de source** | API JSON autorisée | HTML statique côté serveur | Page dynamique JS / interactions |
| **Exécute JavaScript ?** | Non | Non | **Oui** (vrai navigateur) |
| **Vitesse & mémoire** | Très rapide, très léger | Rapide, léger | Plus lent, lance un navigateur |
| **Clics / filtres / captures** | Non | Non | **Oui** (`click`, `fill`, `screenshot`) |
| **Dépendances** | `requests` | `requests` + `beautifulsoup4` | `playwright` + binaire navigateur |

<div class="tip"><strong>Règle de choix :</strong> commencez par vérifier s'il existe une API JSON ; sinon testez <code>requests</code> + <code>BeautifulSoup</code> ; n'utilisez <code>Playwright</code> que lorsque le JavaScript ou les interactions le rendent nécessaire.</div>

<div class="doc-footer">Documentation officielle : <a href="https://requests.readthedocs.io/en/latest/">Requests</a> · <a href="https://www.crummy.com/software/BeautifulSoup/bs4/doc/">Beautiful Soup 4</a> · <a href="https://playwright.dev/python/docs/intro">Playwright Python</a></div>

---

<!-- _class: recap -->

## Module 6 : l'essentiel à retenir

1. **Interactions** : `click()`, `fill()` et `select_option()` pilotent le navigateur avec attente automatique d'actionnabilité ; contrôlez la fin de chargement avec `is_disabled()`.
2. **Interception réseau** : `with page.expect_response("**/api/...") as info:` récupère directement le JSON chargé par JavaScript.
3. **`playwright codegen`** accélère la découverte des `Locator`, mais le code généré doit toujours être relu, structuré et sécurisé.
4. **Complémentarité** : `requests`, `BeautifulSoup` et `Playwright` forment une boîte à outils graduée, du plus léger au plus complet.

<div class="doc-footer">Documentation officielle : <a href="https://playwright.dev/python/docs/input">Actions</a> · <a href="https://playwright.dev/python/docs/network">Network</a> · <a href="https://playwright.dev/python/docs/codegen">Codegen</a></div>

---

<!-- _class: practice -->

## TP 6.1 : Cliquer sur « Charger plus d'offres » jusqu'à tout afficher

Sur `http://127.0.0.1:8765/offres-dynamiques.html`, seules 6 offres s'affichent initialement.

Écrivez un script Playwright qui :
1. Ouvre la page et attend la visibilité de `.offre-card` (`6` cartes initiales).
2. Cible le bouton `page.locator("#btn-charger-plus")` et clique dessus tant qu'il n'est pas désactivé (`not btn.is_disabled()`).
3. Vérifie le nouveau nombre total de cartes `.offre-card`, le texte de `#compteur-offres` et le texte final du bouton.

**Résultat attendu**

```text
Avant clic : 6 cartes
Après clic : 12 cartes
Compteur   : 12 offre(s) affichée(s) sur 12
Bouton     : Toutes les offres sont affichées (désactivé : True)
```

---

<!-- _class: practice -->

## TP 6.2 : Filtrer les offres dynamiques par catégorie et recherche

Sur `http://127.0.0.1:8765/offres-dynamiques.html` (après chargement initial) :
1. Sélectionnez `"VAE"` dans le menu `page.get_by_label("Catégorie")` (`select_option("VAE")`), puis affichez le nombre de cartes visibles et leurs `data-id`.
2. Saisissez ensuite `"Lyon"` dans `page.get_by_label("Rechercher un modèle")` (`fill("Lyon")`).
3. Affichez le nombre de cartes restantes, ainsi que le titre et le prix de l'offre affichée.

**Résultat attendu**

```text
Après filtre Catégorie = 'VAE' : 4 offres -> ['OF-01', 'OF-02', 'OF-07', 'OF-08']
Après recherche = 'Lyon'       : 1 offre  -> OF-01 | Pack VAE Urbain City + Casque LED | 1699,00 €
```

---

<!-- _class: practice compact -->

## TP 6.3 : Intercepter `/api/offres.json` et exporter les offres VAE

1. Utilisez `with page.expect_response("**/api/offres.json") as rep_info:` autour de `page.goto("http://127.0.0.1:8765/offres-dynamiques.html")`.
2. Décodez directement le JSON intercepté (`rep_info.value.json()["offres"]`).
3. Filtrez les offres de catégorie `"VAE"` et écrivez-les dans `donnees/velocite_france/exports/offres_vae.csv` (séparateur `;`, colonnes `id;titre;prix_ttc;remise_pct;ville`).

**Résultat attendu (`exports/offres_vae.csv`)**

```text
id;titre;prix_ttc;remise_pct;ville
OF-01;Pack VAE Urbain City + Casque LED;1699.00;10;Lyon
OF-02;VAE Cargo Famille Edition Printemps;3150.00;12;Bordeaux
OF-07;VAE Pliant Metro + Housse Transport;1520.00;7;Nantes
OF-08;VAE Tout-Chemin Explorer Reconditionne;1990.00;15;Bordeaux
```

---

<!-- _class: recap compact -->

## Récapitulatif général du cours

| Module | Concepts abordés | API, sélecteurs et méthodes clés | Bibliothèques |
| :--- | :--- | :--- | :--- |
| **1. HTTP et `requests`** | Requêtes `GET`, codes `200`/`403`/`404`, `timeout`, `robots.txt` | `requests.get()`, `raise_for_status()`, `.status_code`, `.content`, `.text`, `.json()`, `params=`, `headers=`, `RequestException` | `requests`, `pathlib`, `json` |
| **2. HTML et `BeautifulSoup`** | Balises, classes, attributs `data-*`, liens relatifs | `BeautifulSoup(html, "html.parser")`, `.select()`, `.select_one()`, `.get_text(strip=True)`, `.get()`, `urljoin()` | `beautifulsoup4`, `urllib.parse`, `csv` |
| **3. Pagination et sessions** | Suivi de liens, boucle bornée, séparation collecte / analyse | `requests.Session()`, `session.headers.update()`, `while url:`, `time.sleep()`, `write_bytes()` | `requests`, `beautifulsoup4`, `time` |
| **4. DOM dynamique** | HTML brut vs DOM exécuté par JavaScript, diagnostic Réseau (`F12`), architecture Playwright | Comparaison `requests.text` / DOM, inspection `fetch()`, `Browser` / `BrowserContext` / `Page` | `requests`, `playwright` |
| **5. Prise en main Playwright** | Navigateur *headless* / visible, *locators*, *auto-waiting*, capture | `sync_playwright()`, `launch()`, `new_context()`, `goto()`, `locator()`, `get_by_role()`, `wait_for()`, `count()`, `nth()`, `page.content()`, `screenshot()` | `playwright`, `beautifulsoup4` |
| **6. Interactions et réseau** | Clics, saisie, menus déroulants, interception API, Codegen | `.click()`, `.fill()`, `.select_option()`, `.is_disabled()`, `page.expect_response()`, `playwright codegen` | `playwright`, `csv` |

<div class="doc-footer">Documentation officielle : <a href="https://requests.readthedocs.io/en/latest/">Requests</a> · <a href="https://www.crummy.com/software/BeautifulSoup/bs4/doc/">Beautiful Soup 4</a> · <a href="https://playwright.dev/python/docs/intro">Playwright Python</a> · <a href="https://docs.python.org/fr/3/library/index.html">Bibliothèque standard Python</a></div>
