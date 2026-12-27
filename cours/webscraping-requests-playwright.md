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

Cours progressif avec travaux pratiques.

---

## Le parcours

| Module | Notions abordées | Bibliothèques |
| :--- | :--- | :--- |
| **0. Cadre théorique** | Navigateur vs requête `GET`, en-têtes HTTP, HTML structuré, CSS / XPath, lien *Fondamentaux Python* | Bases Python |
| **1. Protocole HTTP et `requests`** | Requêtes `GET`, codes HTTP, en-têtes, `.content` / `.text` / `.json()`, `robots.txt` | `requests`, `pathlib`, `json` |
| **2. HTML et `BeautifulSoup`** | Arbre HTML, sélecteurs CSS, cellules imbriquées, balises optionnelles, `urljoin()` | `beautifulsoup4`, `urllib.parse`, `csv` |
| **3. Pagination et sessions** | Suivi de `a.suivant`, `requests.Session()`, temporisation, fiches détaillées | `requests`, `beautifulsoup4`, `time` |
| **4. Limites de `requests` et DOM dynamique** | HTML brut vs DOM exécuté par JavaScript, diagnostic Réseau, architecture Playwright | `requests`, `playwright` |
| **5. Fonctionnement de `Playwright`** | Cycle navigateur / contexte / page, *locators*, *auto-waiting*, `page.content()` | `playwright`, `beautifulsoup4` |
| **6. Interactions, calculs client et Codegen** | `click()`, `fill()`, `select_option()`, onglets, modales, `expect_response()`, `codegen` | `playwright`, `csv` |

---

<!-- _class: split has-doc -->

## Qu'est-ce que le web scraping ?

<div>

### Ce que fait un navigateur web
En règle générale, on ouvre une page en ligne avec un **navigateur** (Chrome, Firefox, Safari…). En coulisses, ce navigateur dialogue avec un **serveur distant** qui héberge le site :
1. Il envoie une **requête HTTP**, le plus souvent de type **`GET`**, pour demander une page précise (une URL).
2. Le serveur répond en renvoyant le contenu de la page (souvent du **HTML** ou du **JSON**).
3. Le navigateur met ce contenu en forme à l'écran.

```text
Navigateur ── GET /page-1.html ──▶ Serveur
Navigateur ◀── 200 OK + HTML  ───  Serveur
```

</div>

<div>

### Ce que nous allons faire avec Python
Il est tout à fait possible d'envoyer **exactement la même requête `GET`** depuis un script Python pour communiquer directement avec le serveur distant :
- Python reçoit la même réponse brute que le navigateur.
- Le **web scraping** consiste à automatiser cette collecte pour extraire les informations utiles et les transformer en données exploitables (`list`, `dict`, fichiers CSV).

<div class="note"><strong>L'idée clé :</strong> le navigateur affiche une page web pour un humain ; Python récupère la même réponse pour en extraire automatiquement les données.</div>

</div>

<div class="doc-footer">Documentation officielle : <a href="https://developer.mozilla.org/fr/docs/Web/HTTP/Overview">MDN — Aperçu de HTTP</a> · <a href="https://developer.mozilla.org/fr/docs/Web/HTTP/Methods/GET">MDN — Méthode HTTP GET</a></div>

---

<!-- _class: split has-doc compact -->

## Les en-têtes de requêtes HTTP (*headers*)

<div>

### À quoi servent les en-têtes ?
À chaque requête `GET`, le client joint des **en-têtes** (*headers*) : des paires **`clé: valeur`** qui donnent au serveur du contexte sur l'expéditeur et sur le format attendu.

En Python, on les écrit naturellement avec un **dictionnaire (`dict`)** :

```python
headers = {
    "User-Agent": "CoursPythonScraping/1.0",
    "Accept-Language": "fr-FR",
}
```

<div class="tip">Sans précision, <code>requests</code> envoie un <code>User-Agent</code> comme <code>python-requests/2.x</code> : le serveur reconnaît aussitôt un script plutôt qu'un navigateur.</div>

</div>

<div>

### Ce que les navigateurs populaires envoient
Chrome, Firefox, Edge ou Safari incluent automatiquement plusieurs en-têtes pour s'identifier auprès du serveur :

| En-tête | Rôle | Exemple |
| :--- | :--- | :--- |
| **`User-Agent`** | Identifie le navigateur, son moteur et le système | `Mozilla/5.0 (...) Chrome/131.0` |
| **`Accept`** | Formats de contenu compris | `text/html, application/json` |
| **`Accept-Language`** | Langue préférée de l'utilisateur | `fr-FR,fr;q=0.9,en;q=0.8` |
| **`Referer`** | Page d'origine d'où vient la visite | `https://site.fr/accueil` |

</div>

<div class="doc-footer">Documentation officielle : <a href="https://developer.mozilla.org/fr/docs/Web/HTTP/Headers">MDN — En-têtes HTTP</a> · <a href="https://developer.mozilla.org/fr/docs/Web/HTTP/Headers/User-Agent">MDN — User-Agent</a></div>

---

<!-- _class: split has-doc -->

## Le HTML : une page web vue comme un jeu de données

<div>

### Un langage de balisage imbriqué
Le **HTML** (*HyperText Markup Language*) structure une page web avec des **balises** imbriquées (`<table>`, `<tr>`, `<td>`, `<a>`, `<span>`) et des **attributs** (`class`, `id`, `href`, `data-*`) :

```html
<tr class="ligne-pays" data-pays="France">
  <td>
    <a class="lien-pays"
       href="/pays/detail?slug=france">France</a>
  </td>
  <td>
    <span class="valeur-pib">44 408 $</span>
  </td>
</tr>
```

</div>

<div>

### Le même extrait vu comme des données Python
En web scraping, on peut voir une page HTML comme un **jeu de données imbriqué**, très proche des `list` et `dict` vus dans les *Fondamentaux Python* :

```python
ligne = {
    "pays": "France",
    "href": "/pays/detail?slug=france",
    "valeur_pib": "44 408 $",
}
```

<div class="note"><strong>Objectif :</strong> repérer dans quelles balises et quels attributs se cachent les données utiles pour les récupérer dans des variables Python.</div>

</div>

<div class="doc-footer">Documentation officielle : <a href="https://developer.mozilla.org/fr/docs/Learn/HTML/Introduction_to_HTML/Getting_started">MDN — Débuter avec HTML</a></div>

---

<!-- _class: has-doc compact -->

## Requêter le HTML : sélecteurs CSS et XPath

Plutôt que de fouiller à la main une grande chaîne `str`, on interroge la structure HTML avec un **langage de requête** dédié :
- **Sélecteurs CSS** : syntaxe courte issue de la mise en forme web. On désigne une balise (`tr`), une classe (`.valeur-pib`), un identifiant (`#table-explorateur`), un attribut (`[data-pays="France"]`) ou une imbrication (`tr.ligne-pays a`).
- **XPath** (*XML Path Language*) : langage de **chemins hiérarchiques**, proche d'un chemin de dossiers (`//tr/...`). Plus verbeux, mais très expressif (remonter vers un parent, filtrer selon le texte d'une balise).

| Ce que l'on veut cibler | Sélecteur CSS | Expression XPath |
| :--- | :--- | :--- |
| Toutes les lignes de pays | `tr.ligne-pays` | `//tr[@class="ligne-pays"]` |
| Le lien à l'intérieur d'une ligne | `tr.ligne-pays a.lien-pays` | `//tr[@class="ligne-pays"]//a[@class="lien-pays"]` |
| Un élément par son identifiant (`id`) | `#table-explorateur` | `//*[@id="table-explorateur"]` |
| Une balise par un attribut `data-*` | `[data-pays="France"]` | `//*[@data-pays="France"]` |

<div class="tip"><strong>Dans ce cours :</strong> nous privilégions les <strong>sélecteurs CSS</strong>, plus concis pour débuter et pris en charge directement par <code>BeautifulSoup</code> et <code>Playwright</code>.</div>

<div class="doc-footer">Documentation officielle : <a href="https://developer.mozilla.org/fr/docs/Web/CSS/CSS_selectors">MDN — Sélecteurs CSS</a> · <a href="https://developer.mozilla.org/fr/docs/Web/XPath">MDN — XPath</a></div>

---

<!-- _class: has-doc compact -->

## Faire le lien avec les *Fondamentaux Python*

Le web scraping ne demande pas d'apprendre un nouveau langage : il réutilise directement les bases Python déjà vues.

| Notion des *Fondamentaux Python* | À quoi elle sert concrètement en web scraping |
| :--- | :--- |
| **Chaînes (`str`) et f-strings** | Construire des URL (`f"{base}/page-{n}.html"`), nettoyer du texte (`.strip()`, `.replace()`) |
| **Listes (`list`) et dictionnaires (`dict`)** | Envoyer des `headers`, lire un JSON, stocker les données extraites avant export |
| **Conditions (`if`, `is not None`)** | Vérifier qu'une balise optionnelle existe avant de lire son contenu |
| **Boucles (`for`, `while`)** | Parcourir les lignes d'un tableau HTML ou suivre une pagination page par page |
| **Fonctions (`def`), `try / except`, `with`** | Convertir un nombre, gérer une erreur réseau, ouvrir une session ou un fichier |
| **Bibliothèque standard (`pathlib`, `csv`)** | Sauvegarder localement les pages collectées et exporter le résultat en CSV |

<div class="note"><strong>Fil conducteur :</strong> 1. Envoyer une requête (<code>GET</code>) → 2. Cibler les données dans le HTML (sélecteurs CSS) → 3. Nettoyer et exporter avec les fondamentaux Python.</div>

<div class="doc-footer">Rappel : <a href="https://docs.python.org/fr/3/tutorial/index.html">Tutoriel officiel Python</a> · <a href="https://docs.python.org/fr/3/library/index.html">Bibliothèque standard Python</a></div>

---

<!-- _class: split has-doc -->

## Bibliothèque standard et paquets tiers

<div>

Ce cours associe le **langage Python** à deux familles de bibliothèques :
- **La bibliothèque standard** (livrée avec Python, sans installation) : `pathlib`, `urllib.parse`, `json`, `csv`, `time`, `http.server`.
- **Des paquets tiers** (publiés sur **PyPI**) : `requests`, `beautifulsoup4` (importé sous `bs4`) et `playwright`.

Un **paquet tiers** est un ensemble de modules distribués en dehors de la bibliothèque standard pour fournir une API spécialisée (requêtes HTTP, analyse HTML, pilotage de navigateur).

</div>

<div>

### Exécuter les scripts avec `uv`

```bash
# Modules 1 à 4 (requests + beautifulsoup4)
uv run --no-project --with requests --with beautifulsoup4 python script.py

# Modules 5 et 6 (Playwright + Chromium)
uv run --no-project --with playwright python -m playwright install chromium
uv run --no-project --with playwright --with beautifulsoup4 python script_pw.py
```

<div class="note">Les paquets tiers complètent la bibliothèque standard : <code>pathlib</code>, <code>urllib.parse</code> et <code>csv</code> restent utilisés dans tous les modules.</div>

</div>

<div class="doc-footer">Documentation officielle : <a href="https://docs.python.org/fr/3/library/index.html">Bibliothèque standard Python</a> · <a href="https://docs.python.org/fr/3/tutorial/venv.html">Environnements virtuels et paquets</a></div>

---

## Les deux sites supports : cours et travaux pratiques

- **Cours** : [https://eco-indicators.netlify.app](https://eco-indicators.netlify.app)
- **Travaux pratiques** : [https://fc26players.netlify.app](https://fc26players.netlify.app)

---

<!-- _class: lead -->

# 1. Protocole HTTP et bibliothèque `requests`

Envoyer des requêtes `GET`, contrôler les codes de statut et lire du JSON

---

<!-- _class: split cmd -->

## Envoyer une requête `GET` et vérifier la réponse

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">requests.get() / status_code</span> <strong>Intention :</strong> récupérer une ressource par son URL, contrôler le code HTTP et interrompre le script en cas d'erreur.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>r = requests.get(url, timeout=10)</code> · <code>r.raise_for_status()</code></div>
</div>

<div>

```python
import requests

url = "https://eco-indicators.netlify.app/pays/page-1.html"
r = requests.get(url, timeout=10)

print(r.status_code)              # 200
print(r.headers["Content-Type"])  # text/html; charset=UTF-8
print(len(r.content))             # 16527 octets
r.raise_for_status()              # lève HTTPError si >= 400
```

</div>

<div>

### Codes de réponse HTTP essentiels

| Code | Signification | Action attendue |
| :---: | :--- | :--- |
| `200` | Succès (*OK*) | Exploiter `.content`, `.text` ou `.json()` |
| `301`/`302` | Redirection | Suivie par défaut par `requests` |
| `403` | Accès refusé (*Forbidden*) | Arrêter, ne pas contourner |
| `404` | Introuvable (*Not Found*) | Vérifier l'URL ou traiter l'absence |
| `429` | Trop de requêtes | Espacer fortement les appels |
| `5xx` | Erreur serveur | Réessayer plus tard |

<div class="warn"><strong>Fixez toujours <code>timeout=10</code> :</strong> sans délai maximal, un serveur qui ne répond pas bloque le programme indéfiniment.</div>

</div>

<div class="doc-footer">Documentation officielle : <a href="https://requests.readthedocs.io/en/latest/user/quickstart/">Requests — Quickstart</a> · <a href="https://developer.mozilla.org/fr/docs/Web/HTTP/Status">MDN — Codes de réponse HTTP</a></div>

---

<!-- _class: split cmd -->

## Choisir entre `.content`, `.text` et `.json()`

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">.content / .text / .json()</span> <strong>Intention :</strong> enregistrer les octets bruts sans réencodage, lire du texte simple ou décoder directement une réponse JSON.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>Path("p.html").write_bytes(r.content)</code> · <code>data = r.json()</code></div>
</div>

<div>

```python
from pathlib import Path
import requests

base = "https://eco-indicators.netlify.app"

# 1. Sauvegarder du HTML brut (bytes)
r_html = requests.get(f"{base}/pays/page-1.html", timeout=10)
r_html.raise_for_status()
Path("econ_page1.html").write_bytes(r_html.content)

# 2. Décoder une API JSON (dict / list Python)
r_api = requests.get(f"{base}/api/regions.json", timeout=10)
r_api.raise_for_status()
regions = r_api.json()["regions"]
print("Régions :", len(regions))   # 7
```

</div>

<div>

### Quand utiliser chaque propriété ?

| Accès | Type Python | Cas d'usage |
| :--- | :---: | :--- |
| `r.content` | `bytes` | Écrire un fichier (`write_bytes`) ou nourrir `BeautifulSoup` |
| `r.text` | `str` | Lire `robots.txt`, un fichier `.js` ou du texte court |
| `r.json()` | `dict` / `list` | Endpoint JSON (`/api/regions.json`, `/api/leagues.json`) |

<div class="tip"><strong>Premier réflexe :</strong> lorsqu'un site propose un endpoint JSON autorisé, <code>r.json()</code> fournit directement des structures Python sans analyse HTML.</div>

</div>

<div class="doc-footer">Documentation officielle : <a href="https://requests.readthedocs.io/en/latest/user/quickstart/">Requests — Contenu de réponse</a> · <a href="https://docs.python.org/fr/3/library/json.html">Python — Module json</a></div>

---

<!-- _class: split cmd -->

## Paramètres, en-têtes, erreurs et `robots.txt`

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">headers / params / RequestException</span> <strong>Intention :</strong> identifier proprement le script, passer des paramètres d'URL et intercepter les erreurs HTTP ou réseau.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>requests.get(url, params={...}, headers={"User-Agent": "..."}, timeout=10)</code></div>
</div>

<div>

```python
import requests

headers = {"User-Agent": "CoursPythonScraping/1.0"}
try:
    r = requests.get(
        "https://eco-indicators.netlify.app/inexistant",
        headers=headers,
        timeout=5,
    )
    r.raise_for_status()
except requests.HTTPError as err:
    print("Erreur HTTP :", err.response.status_code)
except requests.RequestException as err:
    print("Erreur réseau :", err)
```

</div>

<div>

### Vérifier `/robots.txt` et le cadre légal
Avant toute collecte sur un site externe :
1. Consulter **`/robots.txt`** (`Allow`, `Disallow`, `Sitemap`) et les conditions d'utilisation.
2. Identifier le script avec un `User-Agent` clair et limiter la fréquence des appels.
3. Ne jamais contourner un code `403`, une authentification ou un CAPTCHA.
4. Ne pas collecter de données personnelles sans base légale.

<div class="note"><code>requests.RequestException</code> regroupe toutes les exceptions réseau et HTTP (<code>Timeout</code>, <code>ConnectionError</code>, <code>HTTPError</code>).</div>

</div>

<div class="doc-footer">Documentation officielle : <a href="https://requests.readthedocs.io/en/latest/api/">Requests — Exceptions</a> · <a href="https://docs.python.org/fr/3/library/urllib.robotparser.html">Python — urllib.robotparser</a></div>

---

<!-- _class: recap -->

## Module 1 : l'essentiel à retenir

1. **`requests.get(url, timeout=10)`** envoie une requête HTTP `GET` et renvoie un objet `Response` (`status_code`, `headers`, `content`, `text`, `json()`).
2. **`raise_for_status()`** transforme tout code `4xx` / `5xx` en exception `HTTPError`, interceptée via `try / except requests.RequestException`.
3. **`.content` + `write_bytes()`** sauvegarde fidèlement une page HTML ; **`.json()`** décode directement une réponse d'API JSON.
4. **Règles d'accès** : consultez `/robots.txt`, déclarez un `User-Agent` propre et respectez les refus d'accès.

<div class="doc-footer">Documentation officielle : <a href="https://requests.readthedocs.io/en/latest/user/quickstart/">Requests — Quickstart</a> · <a href="https://requests.readthedocs.io/en/latest/api/">Requests — API</a></div>

---

<!-- _class: practice -->

## TP 1.1 : Contrôler `robots.txt` et les codes HTTP sur `fc26players.netlify.app`

Écrivez un script qui interroge `/robots.txt`, `/` et `/inexistant` sur `https://fc26players.netlify.app` (`timeout=10`). Pour chaque chemin, affichez le `status_code`, l'en-tête `Content-Type` et vérifiez le comportement de `raise_for_status()` dans un bloc `try / except requests.HTTPError`.

**Ce que vous devez observer**
- `/robots.txt` : code `200`, `text/plain`, aucune erreur.
- `/` : code `200`, `text/html`, aucune erreur.
- `/inexistant` : code `404`, `raise_for_status()` déclenche bien une `HTTPError`.

---

<!-- _class: practice -->

## TP 1.2 : Sauvegarder la page 1 du classement FC 26

1. Envoyez une requête `GET` vers `https://fc26players.netlify.app/joueurs/page-1.html` (`timeout=10`) avec un en-tête `User-Agent: FC26TP/1.0`.
2. Vérifiez le statut avec `raise_for_status()`.
3. Enregistrez `r.content` dans `fc26_page1.html` grâce à `write_bytes()`, puis affichez le code HTTP et la taille en octets (`len(r.content)`).

**Ce que vous devez observer**
- Code HTTP `200` et une taille autour de `35 330` octets.
- Le fichier `fc26_page1.html` est bien créé dans votre dossier courant et s'ouvre avec du code HTML lisible.

---

<!-- _class: practice -->

## TP 1.3 : Consommer l'API JSON `/api/leagues.json`

1. Interrogez `https://fc26players.netlify.app/api/leagues.json` avec `requests.get()` et décodez le résultat avec `.json()`.
2. Affichez le nombre total de ligues représentées (`count`).
3. Parcourez les **3 premières ligues** (`leagues[:3]`) et affichez leur nom (`league_name`), leur nombre de joueurs (`nb_joueurs`) et leur note moyenne (`note_moyenne`).

**Ce que vous devez observer**
- `15` ligues au total dans le Top 500.
- En tête : **Premier League** (`140` joueurs, moy. `82.71`), **La Liga** (`88`, moy. `83.18`) et **Serie A** (`82`, moy. `82.41`).

---

<!-- _class: lead -->

# 2. HTML, sélecteurs CSS et `BeautifulSoup`

Cibler des balises précises, nettoyer des valeurs imbriquées et gérer les champs optionnels

---

<!-- _class: split cmd -->

## Construire l'arbre HTML et cibler avec `select` / `select_one`

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">BeautifulSoup / select / select_one</span> <strong>Intention :</strong> analyser un document HTML et sélectionner des balises grâce aux sélecteurs CSS.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>soup = BeautifulSoup(html, "html.parser")</code> · <code>soup.select("tr.ligne-pays")</code> · <code>tr.select_one("a.lien-pays")</code></div>
</div>

<div>

Extrait de `eco-indicators.netlify.app/pays/page-1.html` :

```html
<tr class="ligne-pays" data-rang="1" data-pays="Luxembourg">
  <td>
    <a class="lien-pays" href="/pays/detail?slug=luxembourg">Luxembourg</a>
    <small class="region-tag">Europe &amp; Central Asia</small>
  </td>
  <td class="num col-pib">
    <span class="valeur-pib">116 965,6 $</span>
    <span class="badge-revenu">High income</span>
  </td>
</tr>
```

</div>

<div>

```python
from bs4 import BeautifulSoup

soup = BeautifulSoup(r.content, "html.parser")
lignes = soup.select("tr.ligne-pays")   # 20 lignes
tr = lignes[0]

pays = tr.select_one("a.lien-pays").get_text(strip=True)
pib = tr.select_one(".valeur-pib").get_text(strip=True)
print(pays, "->", pib)   # Luxembourg -> 116 965,6 $
```

<div class="warn"><strong>Pourquoi ne pas lire toute la cellule <code>td.col-pib</code> ?</strong> Son texte mélange <code>"116 965,6 $"</code> et <code>"High income"</code>. Cibler <code>.valeur-pib</code> isole la valeur utile.</div>

</div>

<div class="doc-footer">Documentation officielle : <a href="https://www.crummy.com/software/BeautifulSoup/bs4/doc/">Beautiful Soup 4</a> · <a href="https://developer.mozilla.org/fr/docs/Web/CSS/CSS_selectors">MDN — Sélecteurs CSS</a></div>

---

<!-- _class: split cmd -->

## Attributs `data-*`, balises optionnelles et `urljoin()`

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">.get() / is not None / urljoin()</span> <strong>Intention :</strong> lire les attributs HTML, gérer les balises parfois absentes et reconstruire des URL complètes.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>tr.get("data-region")</code> · <code>alerte = tr.select_one(".alerte-inflation")</code> · <code>urljoin(base, href)</code></div>
</div>

<div>

Sur `eco-indicators.netlify.app`, le badge `.alerte-inflation` n'apparaît que si l'inflation atteint `10 %` :

```python
from urllib.parse import urljoin

base = "https://eco-indicators.netlify.app/"
lien = tr.select_one("a.lien-pays")
alerte = tr.select_one(".alerte-inflation")

fiche = {
    "pays": lien.get_text(strip=True),
    "region": tr.get("data-region"),
    "alerte_inflation": alerte is not None,
    "url": urljoin(base, lien["href"]),
}
```

</div>

<div>

### Nettoyer une valeur formatée en nombre Python

```python
def nettoyer_nombre_fr(texte):
    propre = (
        texte.replace("$", "")
        .replace("%", "")
        .replace("\xa0", "")
        .replace(" ", "")
        .replace(",", ".")
        .strip()
    )
    return float(propre)

print(nettoyer_nombre_fr("116 965,6 $"))  # 116965.6
```

<div class="tip"><strong>Attention à <code>\xa0</code> :</strong> les pages HTML utilisent souvent l'espace insécable (<code>&amp;nbsp;</code>) comme séparateur de milliers.</div>

</div>

<div class="doc-footer">Documentation officielle : <a href="https://www.crummy.com/software/BeautifulSoup/bs4/doc/#get-text">Beautiful Soup — get_text()</a> · <a href="https://docs.python.org/fr/3/library/urllib.parse.html#urllib.parse.urljoin">Python — urllib.parse.urljoin()</a></div>

---

<!-- _class: recap -->

## Module 2 : l'essentiel à retenir

1. **`BeautifulSoup(r.content, "html.parser")`** analyse le HTML reçu sans bibliothèque C externe.
2. **Sélecteurs précis** : partez toujours de la ligne courante (`tr.select_one(...)`) et ciblez la balise interne exacte (`.valeur-pib`, `em.note-ovr`) pour exclure les badges voisins.
3. **Balises optionnelles** : testez toujours `element is not None` avant d'appeler `.get_text()`.
4. **Normalisation** : lisez les métadonnées dans les attributs `data-*`, convertissez les chaînes formatées en `int`/`float`, et reconstruisez les liens relatifs avec `urljoin()`.

<div class="doc-footer">Documentation officielle : <a href="https://www.crummy.com/software/BeautifulSoup/bs4/doc/">Beautiful Soup 4</a> · <a href="https://docs.python.org/fr/3/library/urllib.parse.html">urllib.parse</a></div>

---

<!-- _class: practice -->

## TP 2.1 : Inspecter le tableau HTML de `/joueurs/page-1.html`

À partir du fichier sauvegardé au TP 1.2 (`fc26_page1.html`) :
1. Analysez le HTML avec `BeautifulSoup(..., "html.parser")` et affichez le titre `<title>`.
2. Sélectionnez toutes les lignes `tr.ligne-joueur` et affichez leur nombre.
3. Sur la **première ligne**, extrayez et affichez le nom (`a.lien-joueur`), les postes (`.postes`), le club (`data-club`), la ligue (`data-ligue`), la note (`em.note-ovr`) et l'URL complète de la fiche (`urljoin("https://fc26players.netlify.app/", href)`).

**Ce que vous devez observer**
- Titre : `Classement — Page 1 | FC26 Scouting` et `50` lignes de joueurs sur la page.
- 1er joueur : **K. Mbappé** (`ST, LW, LM`), **Real Madrid** (`La Liga`), note `91`.
- URL reconstituée : `https://fc26players.netlify.app/joueur/detail?id=231747`.

---

<!-- _class: practice -->

## TP 2.2 : Isoler la note globale et convertir la valeur marchande

Dans chaque ligne `tr.ligne-joueur`, la cellule note contient `<em class="note-ovr">91</em>` et `<span class="badge-pot">Pot. 94</span>`, et la valeur marchande est formatée en `€173.5M`, `€850K` ou `N/D`.

1. Écrivez `convertir_valeur_eur(texte)` qui renvoie un `int` en euros (`€173.5M` → `173500000`, `€850K` → `850000`, `N/D` → `None`).
2. Extrayez les 50 joueurs de la page 1 en ciblant `em.note-ovr` et `.valeur-eur`.
3. Affichez les 3 premiers joueurs (nom, note globale, valeur en euros), ainsi que la valeur moyenne et l'âge moyen de la page 1.

**Ce que vous devez observer**
- Top 3 : **K. Mbappé** (`91`, `173 500 000`), **M. Salah** (`91`, `82 000 000`), **J. Bellingham** (`90`, `174 500 000`).
- Sur la page 1 : valeur moyenne d'environ `94 220 000` € et âge moyen d'environ `27.22` ans.

---

<!-- _class: practice -->

## TP 2.3 : Repérer la balise optionnelle `.badge-pepite` et exporter en CSV

Le badge `<span class="badge-pepite">Pépite</span>` n'est présent que pour les joueurs âgés de `<= 21` ans ayant un potentiel `>= 87`.

1. Sur les 50 joueurs de la page 1, détectez la présence de `.badge-pepite` (`select_one(".badge-pepite") is not None`) et affichez les joueurs concernés.
2. Exportez les 50 joueurs de la page 1 dans `fc26_page1.csv` (séparateur `;`, colonnes `id;nom;club;ligue;age;ovr;valeur_eur;pepite`).

**Ce que vous devez observer**
- Une seule pépite sur la page 1 : **Lamine Yamal**.
- Le fichier `fc26_page1.csv` est créé avec `50` lignes de joueurs (plus la ligne d'en-tête).

---

<!-- _class: lead -->

# 3. Pagination, `requests.Session` et séparation collecte / analyse

Collecter plusieurs pages proprement, temporiser et agréger hors-ligne

---

<!-- _class: split cmd -->

## Suivre une pagination multi-pages avec `requests.Session()`

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">requests.Session() / while url:</span> <strong>Intention :</strong> réutiliser la connexion HTTP et les en-têtes sur une série de pages en suivant le lien <code>a.suivant</code>.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>with requests.Session() as s:</code> · <code>suiv = soup.select_one("a.suivant")</code> · <code>time.sleep(0.1)</code></div>
</div>

<div>

Collecte des 9 pages de `eco-indicators.netlify.app` (**167 pays**) :

```python
from pathlib import Path
import time
from urllib.parse import urljoin
from bs4 import BeautifulSoup
import requests

dossier = Path("captures_econ")
dossier.mkdir(exist_ok=True)
url = "https://eco-indicators.netlify.app/pays/page-1.html"
num, max_pages = 1, 20

with requests.Session() as session:
    session.headers.update({"User-Agent": "CoursPythonScraping/1.0"})
    while url and num <= max_pages:
        r = session.get(url, timeout=10)
        r.raise_for_status()
        (dossier / f"page-{num:02d}.html").write_bytes(r.content)
        soup = BeautifulSoup(r.content, "html.parser")
        suiv = soup.select_one("a.suivant")
        url = urljoin(url, suiv["href"]) if suiv else None
        num += 1
        time.sleep(0.1)
```

</div>

<div>

### Bonnes pratiques de collecte multi-pages
1. **Séparer collecte et analyse** : sauvegardez d'abord les fichiers HTML localement (`page-01.html`…), puis affinez vos calculs `BeautifulSoup` hors-ligne.
2. **Garde-fou `max_pages`** : évite toute boucle infinie si un site boucle sur lui-même.
3. **Pause `time.sleep()`** : évite de saturer un serveur distant.

<div class="note">Sur <code>eco-indicators.netlify.app</code>, cette boucle collecte les 9 pages (167 pays) et repère hors-ligne 11 pays portant <code>.alerte-inflation</code> (inflation &gt;= 10 %).</div>

</div>

<div class="doc-footer">Documentation officielle : <a href="https://requests.readthedocs.io/en/latest/user/advanced/#session-objects">Requests — Session</a> · <a href="https://docs.python.org/fr/3/library/time.html#time.sleep">Python — time.sleep()</a></div>

---

<!-- _class: split cmd -->

## Analyser hors-ligne et croiser plusieurs pages sauvegardées

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">Collecte → Stockage → Analyse</span> <strong>Intention :</strong> dissocier le téléchargement réseau de l'analyse <code>BeautifulSoup</code> pour itérer rapidement sans solliciter le serveur.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>for f in sorted(Path("captures").glob("page-*.html")): soup = BeautifulSoup(f.read_bytes(), "html.parser")</code></div>
</div>

<div>

Une fois les 9 pages de `eco-indicators.netlify.app` enregistrées localement :

```python
from pathlib import Path
from bs4 import BeautifulSoup

alertes = []
for f in sorted(Path("captures_econ").glob("page-*.html")):
    soup = BeautifulSoup(f.read_bytes(), "html.parser")
    for tr in soup.select("tr.ligne-pays"):
        if tr.select_one(".alerte-inflation") is not None:
            alertes.append(tr.get("data-pays"))

print("Pays en alerte inflation (>= 10 %) :", len(alertes))  # 11
```

</div>

<div>

### Pourquoi séparer collecte et analyse ?
- **Zéro surcharge serveur** : vous pouvez corriger vos sélecteurs ou ajouter des agrégations 20 fois sans refaire une seule requête HTTP.
- **Reproductibilité** : les fichiers HTML sauvegardés figent l'état exact observé lors de la collecte.
- **Contrôle qualité** : vérifier le nombre de pages et le nombre total d'éléments avant d'exporter en CSV.

<div class="tip">Sur un site moderne, la page détail (<code>/pays/detail?slug=...</code>) est souvent générée en JavaScript : nous verrons au Module 4 pourquoi <code>requests</code> ne suffit pas pour la lire.</div>

</div>

<div class="doc-footer">Documentation officielle : <a href="https://www.crummy.com/software/BeautifulSoup/bs4/doc/">Beautiful Soup 4</a> · <a href="https://docs.python.org/fr/3/library/pathlib.html#pathlib.Path.glob">Python — Path.glob()</a></div>

---

<!-- _class: recap -->

## Module 3 : l'essentiel à retenir

1. **`requests.Session()`** mutualise la connexion TCP et les en-têtes ; utilisez-la dans un bloc `with`.
2. **Pagination HTML** : suivez `a.suivant` avec `urljoin()`, arrêtez-vous quand le lien disparaît et imposez une limite `max_pages`.
3. **Collecte / analyse séparées** : sauvegardez les pages HTML localement avec `write_bytes()`, puis exécutez vos agrégations `BeautifulSoup` hors-ligne.
4. **Temporisation** : ajoutez `time.sleep()` entre deux requêtes pour ménager le serveur distant.

<div class="doc-footer">Documentation officielle : <a href="https://requests.readthedocs.io/en/latest/user/advanced/">Requests — Session</a> · <a href="https://docs.python.org/fr/3/library/time.html">Python — time</a></div>

---

<!-- _class: practice -->

## TP 3.1 : Collecter les 10 pages des 500 joueurs FC 26 avec `Session`

1. Créez le dossier `captures_fc26/`.
2. Avec `requests.Session()` et `time.sleep(0.1)`, parcourez automatiquement `https://fc26players.netlify.app/joueurs/page-1.html` en suivant le lien `a.suivant` (`urljoin`) jusqu'à la dernière page (borne `max_pages = 15`).
3. Enregistrez chaque page sous `page-01.html` … `page-10.html` et affichez le nombre de fichiers sauvegardés.

**Ce que vous devez observer**
- Exactement `10` fichiers collectés (`page-01.html` à `page-10.html`).
- La boucle s'arrête d'elle-même dès que `a.suivant` disparaît (sans atteindre `max_pages = 15`).

---

<!-- _class: practice -->

## TP 3.2 : Analyser hors-ligne les 500 joueurs sauvegardés

Sans effectuer aucune nouvelle requête HTTP, lisez les 10 fichiers dans `captures_fc26/` avec `BeautifulSoup` :
1. Extrayez tous les joueurs (`id`, `nom`, `club`, `ligue`, `nation`, `age`, `ovr`, `valeur_eur`, `pepite`).
2. Comptez le nombre total de joueurs et de pépites (`.badge-pepite`).
3. Affichez le **Top 5 des ligues**, le **Top 3 des clubs** et le **Top 3 des nationalités** sur les 500 joueurs.

**Ce que vous devez observer**
- `500` joueurs au total, dont `15` pépites.
- **Top 5 ligues** : `Premier League` (`140`), `La Liga` (`88`), `Serie A` (`82`), `Bundesliga` (`60`), `Pro League` (`38`).
- **Top 3 clubs** : `Real Madrid` (`20`), `Arsenal` (`19`), `FC Barcelona` (`18`).
- **Top 3 nations** : `Spain` (`63`), `Brazil` (`47`), `France` (`46`).

---

<!-- _class: practice -->

## TP 3.3 : Consolider et exporter les 500 joueurs en CSV

À partir des 500 joueurs extraits hors-ligne au TP 3.2 :
1. Exportez la liste complète dans `fc26_500_joueurs.csv` (UTF-8, séparateur `;`, colonnes `id;nom;club;ligue;nation;age;ovr;valeur_eur;pepite`).
2. Comparez vos effectifs par ligue (issus du HTML paginé) avec ceux de `/api/leagues.json` (TP 1.3) et affichez le résultat de la comparaison (`==`).

**Ce que vous devez observer**
- Le fichier `fc26_500_joueurs.csv` contient `500` lignes de joueurs.
- La comparaison entre les effectifs extraits du HTML et ceux de l'API JSON renvoie `True`.

---

<!-- _class: lead -->

# 4. Limites de `requests` et passage au DOM dynamique

Comprendre quand JavaScript rend un navigateur piloté nécessaire

---

<!-- _class: split has-doc -->

## HTML brut (`requests`) vs DOM exécuté (navigateur)

<div>

### Ce qui se passe sur `eco-indicators.netlify.app/explorateur.html`

```python
import requests
from bs4 import BeautifulSoup

url = "https://eco-indicators.netlify.app/explorateur.html"
r = requests.get(url, timeout=10)
soup = BeautifulSoup(r.content, "html.parser")

print(r.status_code)                      # 200
print(len(soup.select(".ligne-dyn")))     # 0 !
print(soup.select_one("#table-explorateur").get_text(strip=True))
# Chargement des données économiques...
```

`requests` reçoit le HTML initial **avant** exécution de `/assets/explorateur.js`.

</div>

<div>

### Pourquoi le navigateur affiche 15 pays (puis 167) ?

```text
1. GET /explorateur.html     → tableau vide + <script src="/assets/explorateur.js">
2. Moteur JS du navigateur   → exécute explorateur.js → fetch("/api/indicators.json")
3. Manipulation du DOM       → injecte 15 <tr class="ligne-dyn">
4. Interactions utilisateur  → filtres, bouton « Charger plus », modales, onglets
```

<div class="warn"><strong>Un code <code>200 OK</code> ne prouve pas que les données sont dans le HTML :</strong> comparez toujours la réponse de <code>requests</code> avec l'onglet <em>Éléments</em> du navigateur (<code>F12</code>).</div>

</div>

<div class="doc-footer">Documentation officielle : <a href="https://developer.mozilla.org/fr/docs/Web/API/Document_Object_Model">MDN — Modèle objet de document (DOM)</a></div>

---

<!-- _class: split has-doc -->

## Quand Playwright devient-il vraiment indispensable ?

<div>

### Étape 1 : toujours inspecter l'onglet Réseau (`F12`)
Si une page dynamique ne fait qu'afficher un fichier JSON public (ex. `/api/indicators.json`), `requests.get(...).json()` reste plus simple et plus rapide qu'un navigateur.

### Étape 2 : les cas où même le JSON ne suffit plus
Sur `eco-indicators.netlify.app` :
- **Calculs exécutés uniquement en JavaScript** : sur `/comparateur.html`, l'*Indice synthétique éco-social* et le *Score composite* de la modale de `/explorateur.html` n'existent dans aucun fichier JSON.
- **Parcours interactifs** : boutons *« Charger plus »*, filtres combinés, onglets dynamiques (`role="tab"`), modales (`role="dialog"`), captures visuelles.

</div>

<div>

### Architecture interne de Playwright
Développé par Microsoft (open source), Playwright pilote **Chromium**, **Firefox** et **WebKit** depuis Python via un canal persistant :

```text
Script Python (playwright.sync_api)
        │  commandes (goto, click, fill, select_option)
        ▼
Serveur Playwright (protocole DevTools / WebSocket)
        │  contrôle direct du moteur
        ▼
Navigateur (Chromium / Firefox / WebKit)
  ├── BrowserContext (session isolée : cookies, locale)
  └── Page (onglet : exécute le JS, maintient le DOM)
```

</div>

<div class="doc-footer">Documentation officielle : <a href="https://playwright.dev/python/docs/intro">Playwright Python — Introduction</a> · <a href="https://playwright.dev/python/docs/library">Playwright — Library</a></div>

---

<!-- _class: recap -->

## Module 4 : l'essentiel à retenir

1. **`requests` n'exécute pas JavaScript** : sur `/explorateur.html` ou `/scout.html`, il renvoie `200 OK` mais `0` ligne de données.
2. **Diagnostic avant choix d'outil** : inspectez d'abord le source HTML et l'onglet Réseau (`F12`) pour voir si une API JSON autorisée existe.
3. **Playwright devient indispensable** pour les pages rendues par JavaScript exigeant des interactions (clics, filtres, onglets, modales) ou pour récupérer des valeurs calculées uniquement côté client.

<div class="doc-footer">Documentation officielle : <a href="https://playwright.dev/python/docs/intro">Playwright Python</a> · <a href="https://developer.mozilla.org/fr/docs/Web/API/Document_Object_Model">MDN — DOM</a></div>

---

<!-- _class: practice -->

## TP 4.1 : Constater la limite de `requests` sur `/scout.html` et `/joueur/detail`

1. Interrogez `https://fc26players.netlify.app/scout.html` puis `https://fc26players.netlify.app/joueur/detail?id=231747` avec `requests.get()`.
2. Analysez chaque réponse avec `BeautifulSoup` et affichez :
   - le `status_code` ;
   - le nombre de `.ligne-scout` sur `/scout.html` et de `td[data-stat]` sur `/joueur/detail?id=231747` ;
   - les scripts applicatifs chargés sur chaque page (`script[src^="/assets/"]`).

**Ce que vous devez observer**
- Les deux pages répondent `200`, mais le HTML brut contient **`0`** ligne `.ligne-scout` et **`0`** cellule `td[data-stat]`.
- Les scripts chargés sont `/assets/scout.js` et `/assets/joueur-detail.js` : ce sont eux qui remplissent la page dans le navigateur.

---

<!-- _class: practice -->

## TP 4.2 : Investiguer `/assets/scout.js` et l'API `/api/top500.json`

1. Téléchargez `https://fc26players.netlify.app/assets/scout.js` avec `requests.get()` et vérifiez s'il contient `fetch("/api/top500.json")`.
2. Interrogez directement `https://fc26players.netlify.app/api/top500.json` avec `.json()`, puis affichez le nombre de joueurs et le 500e joueur de la liste.
3. Ouvrez ou téléchargez `https://fc26players.netlify.app/assets/duel.js` et repérez comment est obtenu le *Score pépite U21* affiché sur `/duel.html`.

**Ce que vous devez observer**
- L'appel `fetch("/api/top500.json")` est bien présent dans `scout.js` (`True`), et l'API renvoie directement les `500` joueurs.
- Dans `duel.js`, le *Score pépite U21* n'existe pas dans le JSON : il est calculé uniquement en JavaScript après clic sur `#btn-pepites`.

---

<!-- _class: lead -->

# 5. Fonctionnement et prise en main de `Playwright`

Cycle de vie, *locators*, *auto-waiting* et sauvegarde du DOM rendu

---

<!-- _class: split cmd -->

## Démarrer le navigateur : `sync_playwright`, contexte et page

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">sync_playwright()</span> <strong>Intention :</strong> lancer Chromium, ouvrir un contexte isolé, charger la page avec son JavaScript et fermer proprement le navigateur.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>with sync_playwright() as p:</code> → <code>launch(headless=True)</code> → <code>new_context()</code> → <code>new_page()</code> → <code>goto()</code></div>
</div>

<div>

```python
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    context = browser.new_context(locale="fr-FR")
    page = context.new_page()

    rep = page.goto(
        "https://eco-indicators.netlify.app/explorateur.html",
        wait_until="domcontentloaded",
        timeout=15_000,
    )
    print("Statut :", rep.status, "| Titre :", page.title())
    browser.close()
```

</div>

<div>

### Les trois objets clés
- **`Browser`** : le processus navigateur (`headless=False` ouvre la fenêtre pour observer ; `True` exécute sans fenêtre).
- **`BrowserContext`** : session vierge isolée (cookies, cache, `locale="fr-FR"`, `viewport`).
- **`Page`** : onglet actif sur lequel on navigue et on interagit.

<div class="note">Les délais (<code>timeout</code>) de Playwright sont en <strong>millisecondes</strong> (<code>10_000</code> = 10 s), alors que <code>requests</code> utilise des secondes.</div>

</div>

<div class="doc-footer">Documentation officielle : <a href="https://playwright.dev/python/docs/library">Playwright — Library</a> · <a href="https://playwright.dev/python/docs/api/class-page">Playwright — Page</a></div>

---

<!-- _class: split cmd -->

## Locators et attente automatique (*auto-waiting*)

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">Locator / wait_for()</span> <strong>Intention :</strong> cibler un élément de manière dynamique et attendre que JavaScript l'ait injecté et rendu visible.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>page.locator(".ligne-dyn")</code> · <code>page.get_by_role(...)</code> · <code>page.get_by_label(...)</code> · <code>.wait_for(state="visible")</code></div>
</div>

<div>

Un `Locator` est réévalué à chaque action. Avant un clic ou une saisie, Playwright vérifie automatiquement (*actionability*) que l'élément est attaché au DOM, visible, stable et activé.

```python
lignes = page.locator("tr.ligne-dyn")
lignes.first.wait_for(state="visible", timeout=10_000)

print("Lignes visibles :", lignes.count())   # 15 !
print(lignes.first.locator("a.lien-pays").inner_text())
# Luxembourg
```

</div>

<div>

### Choisir le bon `Locator`

| Méthode | Usage recommandé |
| :--- | :--- |
| `get_by_role("button", name="...")` | Boutons, liens, onglets (`"tab"`) |
| `get_by_label("Région")` | Champs `<input>` et menus `<select>` |
| `get_by_text("...")` | Texte affiché spécifique |
| `locator("tr.ligne-dyn")` | Sélecteur CSS pour les listes / tableaux |

<div class="warn"><strong>Évitez <code>time.sleep()</code> dans Playwright :</strong> utilisez <code>.wait_for(state="visible")</code> pour synchroniser votre script sur l'état réel du DOM.</div>

</div>

<div class="doc-footer">Documentation officielle : <a href="https://playwright.dev/python/docs/locators">Playwright — Locators</a> · <a href="https://playwright.dev/python/docs/actionability">Playwright — Auto-waiting</a></div>

---

<!-- _class: split cmd -->

## Exporter le DOM (`page.content()`) et capturer l'écran

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">page.content() / screenshot()</span> <strong>Intention :</strong> sauvegarder le HTML après exécution JavaScript pour l'analyser hors-ligne avec <code>BeautifulSoup</code>, ou vérifier le rendu visuel.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>Path("dom.html").write_text(page.content(), encoding="utf-8")</code> · <code>page.screenshot(path=..., full_page=True)</code></div>
</div>

<div>

```python
from pathlib import Path

lignes = page.locator("tr.ligne-dyn")
lignes.first.wait_for(state="visible", timeout=10_000)

# 1. Lecture directe via Locator
for i in range(3):
    tr = lignes.nth(i)
    print(tr.get_attribute("data-pays"), tr.locator(".col-pib").inner_text())

# 2. Sauvegarde du DOM rendu + capture d'écran
Path("explorateur_rendu.html").write_text(page.content(), encoding="utf-8")
page.screenshot(path="explorateur.png", full_page=True)
```

</div>

<div>

### Pipeline en deux étapes
1. **Collecte avec `Playwright`** : ouvre la page, attend le rendu JS, sauvegarde `page.content()`.
2. **Analyse avec `BeautifulSoup`** : lit le fichier HTML sauvegardé localement, sans relancer Chromium à chaque ajustement de code.

<div class="tip"><code>page.content()</code> reflète l'état du DOM <strong>à l'instant exact de l'appel</strong> : appelez-le toujours <em>après</em> <code>wait_for(state="visible")</code>.</div>

</div>

<div class="doc-footer">Documentation officielle : <a href="https://playwright.dev/python/docs/api/class-page#page-content">Page.content()</a> · <a href="https://playwright.dev/python/docs/screenshots">Playwright — Screenshots</a></div>

---

<!-- _class: recap -->

## Module 5 : l'essentiel à retenir

1. **Cycle Playwright** : `sync_playwright()` → `browser = p.chromium.launch()` → `context = browser.new_context()` → `page = context.new_page()`.
2. **Synchronisation fiable** : attendez un élément concret avec `locator.first.wait_for(state="visible")` plutôt qu'une pause fixe.
3. **Extraction directe** : `count()`, `nth(i)`, `inner_text()` et `get_attribute()` lisent le DOM rendu.
4. **Pont vers `BeautifulSoup`** : sauvegardez `page.content()` en HTML et vérifiez l'état visuel avec `page.screenshot()`.

<div class="doc-footer">Documentation officielle : <a href="https://playwright.dev/python/docs/locators">Locators</a> · <a href="https://playwright.dev/python/docs/actionability">Auto-waiting</a> · <a href="https://playwright.dev/python/docs/screenshots">Screenshots</a></div>

---

<!-- _class: practice -->

## TP 5.1 : Capturer le DOM rendu de `/scout.html`

Rappel : au TP 4.1, `requests` trouvait `0` ligne `.ligne-scout`.

Écrivez un script Playwright (`uv run --no-project --with playwright python ...`) qui :
1. Ouvre `https://fc26players.netlify.app/scout.html` dans Chromium.
2. Attend la visibilité de `tr.ligne-scout` (`first.wait_for(state="visible", timeout=10_000)`).
3. Affiche le nombre de lignes visibles (`count()`), le texte de `#compteur-joueurs`, le 1er et le 20e joueur affiché.
4. Sauvegarde `page.content()` dans `fc26_scout_rendu.html` et une capture dans `fc26_scout.png`.

**Ce que vous devez observer**
- `20` lignes `.ligne-scout` visibles (contre `0` avec `requests`) et le compteur `20 joueur(s) affiché(s) sur 500`.
- 1er joueur : **K. Mbappé** ; 20e joueur : **Raphinha**.
- Les fichiers `fc26_scout_rendu.html` et `fc26_scout.png` sont créés dans votre dossier courant.

---

<!-- _class: practice -->

## TP 5.2 : Lire une fiche dynamique `/joueur/detail?id=231747` et analyser le DOM hors-ligne

1. Avec Playwright, ouvrez `https://fc26players.netlify.app/joueur/detail?id=231747`, attendez `td[data-stat="pace"]` (`wait_for(state="visible")`) et affichez la vitesse (`pace`), le tir (`shooting`), la clause libératoire (`td[data-champ="clause"]`) et le nombre de styles de jeu (`ul.traits li`).
2. Sans relancer de navigateur, lisez `fc26_scout_rendu.html` (TP 5.1) avec `BeautifulSoup` pour afficher la note minimale, maximale et moyenne des 20 joueurs rendus.

**Ce que vous devez observer**
- Fiche de **K. Mbappé** : vitesse `97`, tir `90`, clause `368 700 000 €`, `7` styles de jeu.
- Analyse hors-ligne des 20 joueurs : note min `89`, max `91`, moyenne `89.45`.

---

<!-- _class: lead -->

# 6. Interactions, calculs client, réseau et Codegen

Piloter filtres, onglets et modales, intercepter des réponses JSON et utiliser `codegen`

---

<!-- _class: split cmd -->

## Interactions : `click()`, `fill()`, `select_option()`, onglets et modales

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">click / fill / select_option</span> <strong>Intention :</strong> déclencher des filtres, charger plus de lignes, changer d'onglet ou ouvrir une modale de détail.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>btn.click()</code> · <code>champ.fill("...")</code> · <code>select.select_option("...")</code> · <code>get_by_role("tab", name="...")</code></div>
</div>

<div>

Exemple sur `eco-indicators.netlify.app/comparateur.html` :

```python
page.goto("https://eco-indicators.netlify.app/comparateur.html")
page.get_by_label("Pays A").select_option("france")
page.get_by_label("Pays B").select_option("germany")
page.get_by_role("button", name="Comparer les deux économies").click()

# Basculer sur le 2e onglet dynamique
page.get_by_role("tab", name="Capital humain & Social").click()
print(page.locator("#tableau-comparaison tbody tr").count())  # 5

# Déclencher le calcul client (absent des JSON !)
page.locator("#btn-indice-composite").click()
print(page.locator("#table-indice-composite tbody tr").first.inner_text())
# 1	Singapore	East Asia & Pacific	95,47
```

</div>

<div>

### Scénarios complexes gérés par Playwright
- **Chargement progressif** : boucler `while not btn.is_disabled(): btn.click()` (ou un nombre borné de clics).
- **Modales (`role="dialog"`)** : cliquer sur le bouton d'une ligne (`btn-detail`), lire la valeur calculée dans la modale, puis cliquer sur `Fermer`.
- **Onglets (`role="tab"`)** : chaque clic remplace dynamiquement le tableau du DOM.

<div class="tip">Sur <code>/comparateur.html</code>, le score <code>95,47</code> de Singapour n'existe dans aucun fichier JSON : seul le navigateur qui exécute <code>comparateur.js</code> le produit.</div>

</div>

<div class="doc-footer">Documentation officielle : <a href="https://playwright.dev/python/docs/input">Playwright — Input Actions</a> · <a href="https://playwright.dev/python/docs/locators">Locators par rôle et label</a></div>

---

<!-- _class: split cmd -->

## Intercepter le réseau (`expect_response`) et utiliser `codegen`

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">expect_response() / codegen</span> <strong>Intention :</strong> capter directement une réponse JSON pendant le chargement ou générer des locators en enregistrant ses actions.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>with page.expect_response("**/api/indicators.json") as info: page.goto(url)</code></div>
</div>

<div>

### Intercepter une réponse API en direct

```python
with page.expect_response("**/api/indicators.json") as rep_info:
    page.goto("https://eco-indicators.netlify.app/explorateur.html")

donnees = rep_info.value.json()
print("Pays interceptés :", donnees["count"])   # 167
```

L'action déclencheuse (`goto`, `click`) doit toujours se trouver **à l'intérieur** du bloc `with`.

</div>

<div>

### Découvrir les locators avec `playwright codegen`

```bash
uv run --no-project --with playwright python -m playwright codegen \
  --target python https://eco-indicators.netlify.app/comparateur.html
```

- Ouvre un navigateur et l'**inspecteur Playwright** côte à côte.
- Propose automatiquement des locators accessibles (`get_by_role`, `get_by_label`).
- **Limites** : ne gère ni les boucles, ni la sauvegarde des données, ni la gestion d'erreurs — le code produit doit toujours être relu et adapté.

</div>

<div class="doc-footer">Documentation officielle : <a href="https://playwright.dev/python/docs/network">Playwright — Network</a> · <a href="https://playwright.dev/python/docs/codegen">Playwright — Codegen</a></div>

---

<!-- _class: has-doc compact -->

## Synthèse comparative : choisir l'outil adapté

| Critère | `requests` + `.json()` | `requests` + `BeautifulSoup` | `Playwright` (+ `BeautifulSoup`) |
| :--- | :--- | :--- | :--- |
| **Source de données** | API JSON autorisée | HTML statique côté serveur | Page dynamique JS, interactions, calculs client |
| **Exécute JavaScript ?** | Non | Non | **Oui** (Chromium, Firefox, WebKit) |
| **Coût mémoire / vitesse** | Très rapide, très léger | Rapide, léger | Plus lourd (lance un navigateur) |
| **Onglets, filtres, modales** | Non | Non | **Oui** (`click`, `fill`, `select_option`) |
| **Captures & réseau** | Non | Non | **Oui** (`screenshot`, `expect_response`) |

<div class="tip"><strong>Démarche progressive :</strong> 1. Vérifier s'il existe une API JSON ; 2. Tester <code>requests</code> + <code>BeautifulSoup</code> ; 3. Passer à <code>Playwright</code> lorsque JavaScript, une interaction ou un calcul client le rend nécessaire.</div>

<div class="doc-footer">Documentation officielle : <a href="https://requests.readthedocs.io/en/latest/">Requests</a> · <a href="https://www.crummy.com/software/BeautifulSoup/bs4/doc/">Beautiful Soup 4</a> · <a href="https://playwright.dev/python/docs/intro">Playwright Python</a></div>

---

<!-- _class: recap -->

## Module 6 : l'essentiel à retenir

1. **Interactions utilisateur** : `click()`, `fill()` et `select_option()` pilotent pagination JS, filtres, onglets (`role="tab"`) et modales (`role="dialog"`).
2. **Données calculées côté client** : seul un navigateur piloté permet d'extraire des scores ou classements générés par JavaScript après clic.
3. **Interception réseau** : `with page.expect_response("**/api/...") as info:` capture directement le JSON échangé en arrière-plan.
4. **`playwright codegen`** aide à trouver des locators propres, mais ne remplace pas la structuration du script.

<div class="doc-footer">Documentation officielle : <a href="https://playwright.dev/python/docs/input">Input</a> · <a href="https://playwright.dev/python/docs/network">Network</a> · <a href="https://playwright.dev/python/docs/codegen">Codegen</a></div>

---

<!-- _class: practice -->

## TP 6.1 : Charger plus de joueurs et filtrer `/scout.html`

Sur `https://fc26players.netlify.app/scout.html` (après attente de `tr.ligne-scout`) :
1. Cliquez une fois sur `#btn-charger-plus` et affichez le nouveau nombre de lignes visibles.
2. Filtrez ensuite avec `page.get_by_label("Ligue").select_option("Ligue 1")` puis `page.get_by_label("Âge maximum").fill("21")`.
3. Affichez les joueurs restants (nom, club, âge et note globale).

**Ce que vous devez observer**
- Après un clic sur *Charger plus*, le tableau passe de `20` à `40` lignes.
- Après filtrage (`Ligue 1` et âge `<= 21`), il reste `3` joueurs du **Paris Saint-Germain** : **D. Doué** (20 ans, `85`), **João Neves** (20 ans, `85`) et **W. Zaïre-Emery** (19 ans, `80`).

---

<!-- _class: practice -->

## TP 6.2 : Piloter le comparateur par onglets sur `/duel.html`

Sur `https://fc26players.netlify.app/duel.html` :
1. Sélectionnez `K. Mbappé` (`"231747"`) dans `get_by_label("Joueur A")` et `Lamine Yamal` (`"277643"`) dans `get_by_label("Joueur B")`.
2. Cliquez sur `get_by_role("button", name="Comparer les deux joueurs")`.
3. Cliquez sur l'onglet `get_by_role("tab", name="Statistiques terrain")`.
4. Extrayez et affichez simplement les 4 premières lignes (`pace`, `shooting`, `passing`, `dribbling`) du `#tableau-duel`.

**Ce que vous devez observer**

| Critère | K. Mbappé | Lamine Yamal | Écart (A - B) |
| :--- | ---: | ---: | ---: |
| Vitesse (PAC) | 97 | 85 | `+12` |
| Tir (SHO) | 90 | 81 | `+9` |
| Passe (PAS) | 81 | 86 | `-5` |
| Dribble (DRI) | 92 | 90 | `+2` |

---

<!-- _class: practice compact -->

## TP 6.3 : Extraire le Top 10 Pépites U21 (calcul côté client) et exporter en CSV

Sur `https://fc26players.netlify.app/duel.html`, le classement *Top 10 Pépites U21* n'existe dans aucun fichier JSON : il est calculé en JavaScript après clic sur `#btn-pepites`.

1. Cliquez sur `page.locator("#btn-pepites")` et attendez `#table-pepites tbody tr`.
2. Extrayez les 10 lignes (`rang`, `nom`, `club`, `age`, `progression`, `score_pepite`).
3. Enregistrez les 10 lignes dans `fc26_top10_pepites.csv` (séparateur `;`) et affichez simplement les 5 premières lignes.

**Ce que vous devez observer (Top 5)**

| Rang | Joueur | Club | Âge | OVR → POT | Score pépite |
| :---: | :--- | :--- | ---: | :---: | ---: |
| 1 | Nico Paz | Como | 20 | 79 → 89 (+10) | `77.30` |
| 2 | Lamine Yamal | FC Barcelona | 17 | 89 → 95 (+6) | `73.00` |
| 3 | A. Güler | Real Madrid | 20 | 81 → 89 (+8) | `72.30` |
| 4 | D. Huijsen | Real Madrid | 20 | 82 → 89 (+7) | `69.80` |
| 5 | W. Zaïre-Emery | Paris Saint-Germain | 19 | 80 → 87 (+7) | `68.90` |

---

<!-- _class: recap compact -->

## Récapitulatif général du cours

| Module | Concepts abordés | API, sélecteurs et méthodes clés | Bibliothèques |
| :--- | :--- | :--- | :--- |
| **1. HTTP et `requests`** | Requêtes `GET`, codes `200`/`403`/`404`, `timeout`, `robots.txt` | `requests.get()`, `raise_for_status()`, `.status_code`, `.content`, `.text`, `.json()`, `headers=`, `params=`, `RequestException` | `requests`, `pathlib`, `json` |
| **2. HTML et `BeautifulSoup`** | Balises imbriquées, classes, attributs `data-*`, éléments optionnels, liens relatifs | `BeautifulSoup(html, "html.parser")`, `.select()`, `.select_one()`, `.get_text(strip=True)`, `.get()`, `urljoin()` | `beautifulsoup4`, `urllib.parse`, `csv` |
| **3. Pagination et sessions** | Suivi de liens, boucle bornée, collecte / analyse séparées, fiches détaillées | `requests.Session()`, `session.headers.update()`, `while url:`, `time.sleep()`, `write_bytes()` | `requests`, `beautifulsoup4`, `time` |
| **4. DOM dynamique** | HTML brut vs DOM exécuté par JavaScript, diagnostic Réseau (`F12`), architecture Playwright | Comparaison `requests.text` / DOM, inspection `fetch()`, `Browser` / `BrowserContext` / `Page` | `requests`, `playwright` |
| **5. Prise en main Playwright** | Navigateur *headless* / visible, *locators*, *auto-waiting*, capture DOM & écran | `sync_playwright()`, `launch()`, `new_context()`, `goto()`, `locator()`, `get_by_role()`, `wait_for()`, `count()`, `nth()`, `page.content()`, `screenshot()` | `playwright`, `beautifulsoup4` |
| **6. Interactions et réseau** | Clics, saisie, menus déroulants, onglets, modales, calculs client, interception API, Codegen | `.click()`, `.fill()`, `.select_option()`, `.is_disabled()`, `page.expect_response()`, `playwright codegen` | `playwright`, `csv` |

<div class="doc-footer">Documentation officielle : <a href="https://requests.readthedocs.io/en/latest/">Requests</a> · <a href="https://www.crummy.com/software/BeautifulSoup/bs4/doc/">Beautiful Soup 4</a> · <a href="https://playwright.dev/python/docs/intro">Playwright Python</a> · <a href="https://docs.python.org/fr/3/library/index.html">Bibliothèque standard Python</a></div>
