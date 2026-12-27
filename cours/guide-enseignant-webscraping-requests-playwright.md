# Guide de l'enseignant — Web scraping avec Python (`requests`, `BeautifulSoup`, `Playwright`)

Ce document accompagne le diaporama [webscraping-requests-playwright.md](./webscraping-requests-playwright.md). Il détaille :

- le déploiement Netlify et le lancement local des deux sites (**EconIndicators** pour le cours, **FC26 Scouting** pour les TP) ;
- les repères d'animation par module ;
- **les corrigés Python complets et vérifiés de tous les travaux pratiques** (Modules 1 à 6).

---

## Préparation de la séance

### 1. Sites web du cours et des TP

| Rôle | URL publiée (Netlify) | Base directory Netlify | Secours hors-ligne (local) |
| :--- | :--- | :--- | :--- |
| **Exemples de cours** (`indicators.csv`, 167 pays) | `https://eco-indicators.netlify.app/` | `sites/econ-indicators` | `python3 sites/econ-indicators/build.py && python3 -m http.server 8001 --directory sites/econ-indicators/dist` |
| **Travaux pratiques** (Kaggle FC 26, 500 joueurs) | `https://fc26players.netlify.app/` | `sites/fc26-players` | `python3 sites/fc26-players/build.py && python3 -m http.server 8002 --directory sites/fc26-players/dist` |

Tous les corrigés ci-dessous pointent directement vers `https://fc26players.netlify.app` (remplaçable par `http://127.0.0.1:8002` en cas de coupure réseau).

### 2. Commandes `uv`

```bash
# Modules 1 à 4
uv run --no-project --with requests --with beautifulsoup4 python mon_script.py

# Modules 5 et 6
uv run --no-project --with playwright python -m playwright install chromium
uv run --no-project --with playwright --with beautifulsoup4 python mon_script_pw.py
```

---

## Module 1 : Protocole HTTP et bibliothèque `requests`

### Repères d'animation
- Montrez d'abord en direct `https://eco-indicators.netlify.app/pays/page-1.html` et `https://eco-indicators.netlify.app/api/regions.json` dans un navigateur, puis faites lancer le TP 1.1 sur `https://fc26players.netlify.app`.

### Corrigé TP 1.1 : Contrôler `robots.txt` et les codes HTTP sur `fc26players.netlify.app`

```python
import requests

base_url = "https://fc26players.netlify.app"

for chemin in ["/robots.txt", "/", "/inexistant"]:
    r = requests.get(f"{base_url}{chemin}", timeout=10)
    ct = r.headers.get("Content-Type", "")
    try:
        r.raise_for_status()
        etat = "OK"
    except requests.HTTPError:
        etat = f"HTTPError ({r.status_code})"
    print(f"{chemin:14s} -> {r.status_code} | {ct} | {etat}")
```

### Corrigé TP 1.2 : Sauvegarder la page 1 du classement FC 26

```python
from pathlib import Path
import requests

r = requests.get(
    "https://fc26players.netlify.app/joueurs/page-1.html",
    headers={"User-Agent": "FC26TP/1.0"},
    timeout=10,
)
r.raise_for_status()

sortie = Path("donnees/velocite_france/exports/fc26_page1.html")
sortie.write_bytes(r.content)

print(f"Code HTTP : {r.status_code} | Taille : {len(r.content)} octets")
print(f"Fichier sauvegardé : {sortie}")
```

### Corrigé TP 1.3 : Consommer l'API JSON `/api/leagues.json`

```python
import requests

r = requests.get("https://fc26players.netlify.app/api/leagues.json", timeout=10)
r.raise_for_status()
data = r.json()

print("Ligues représentées :", data["count"])
for rang, ligue in enumerate(data["leagues"][:3], start=1):
    print(f"{rang}. {ligue['league_name']} — {ligue['nb_joueurs']} joueurs (moy. {ligue['note_moyenne']:.2f})")
```

---

## Module 2 : HTML, sélecteurs CSS et `BeautifulSoup`

### Repères d'animation
- Insistez sur le parallèle entre `.valeur-pib` / `.badge-revenu` (dans le cours EconIndicators) et `em.note-ovr` / `.badge-pot` / `.badge-pepite` (dans les TP FC 26).

### Corrigé TP 2.1 : Inspecter le tableau HTML de `/joueurs/page-1.html`

```python
from pathlib import Path
from urllib.parse import urljoin
from bs4 import BeautifulSoup

html = Path("donnees/velocite_france/exports/fc26_page1.html").read_bytes()
soup = BeautifulSoup(html, "html.parser")
lignes = soup.select("tr.ligne-joueur")

j0 = lignes[0]
lien = j0.select_one("a.lien-joueur")
postes = j0.select_one(".postes").get_text(strip=True)
ovr = j0.select_one("em.note-ovr").get_text(strip=True)

print("Titre :", soup.title.get_text(strip=True))
print("Joueurs sur la page 1 :", len(lignes))
print(f"1er : {lien.get_text(strip=True)} ({postes}) | {j0.get('data-club')} ({j0.get('data-ligue')}) | OVR {ovr}")
print("URL :", urljoin("https://fc26players.netlify.app/", lien["href"]))
```

### Corrigé TP 2.2 : Isoler la note globale et convertir la valeur marchande

```python
from pathlib import Path
from bs4 import BeautifulSoup


def convertir_valeur_eur(texte):
    """Convertit '€173.5M' ou '€850K' en entier en euros, ou None si 'N/D'."""
    t = texte.strip()
    if t == "N/D":
        return None
    t = t.replace("€", "").strip()
    if t.endswith("M"):
        return int(round(float(t[:-1]) * 1_000_000))
    if t.endswith("K"):
        return int(round(float(t[:-1]) * 1_000))
    return int(t)


soup = BeautifulSoup(Path("donnees/velocite_france/exports/fc26_page1.html").read_bytes(), "html.parser")
joueurs_p1 = []
for tr in soup.select("tr.ligne-joueur"):
    joueurs_p1.append({
        "id": tr.get("data-id"),
        "nom": tr.select_one("a.lien-joueur").get_text(strip=True),
        "club": tr.get("data-club"),
        "ligue": tr.get("data-ligue"),
        "age": int(tr.select_one(".col-age").get_text(strip=True)),
        "ovr": int(tr.select_one("em.note-ovr").get_text(strip=True)),
        "valeur_eur": convertir_valeur_eur(tr.select_one(".valeur-eur").get_text(strip=True)),
        "pepite": tr.select_one(".badge-pepite") is not None,
    })

vals = [j["valeur_eur"] for j in joueurs_p1 if j["valeur_eur"] is not None]
age_moy = round(sum(j["age"] for j in joueurs_p1) / len(joueurs_p1), 2)
print("Top 3 :", [(j["nom"], j["ovr"], j["valeur_eur"]) for j in joueurs_p1[:3]])
print(f"Valeur moyenne (page 1) : {round(sum(vals) / len(vals))} EUR | Âge moyen : {age_moy} ans")
```

### Corrigé TP 2.3 : Repérer `.badge-pepite` et exporter en CSV

```python
import csv
from pathlib import Path

pepites = [j["nom"] for j in joueurs_p1 if j["pepite"]]
print(f"Pépites détectées sur la page 1 ({len(pepites)}) : {pepites}")

sortie = Path("donnees/velocite_france/exports/fc26_page1.csv")
with sortie.open("w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter=";")
    w.writerow(["id", "nom", "club", "ligue", "age", "ovr", "valeur_eur", "pepite"])
    for j in joueurs_p1:
        w.writerow([j["id"], j["nom"], j["club"], j["ligue"], j["age"], j["ovr"], j["valeur_eur"] or "", j["pepite"]])

print(f"Export CSV créé : {len(joueurs_p1)} lignes de données (+ 1 en-tête)")
```

---

## Module 3 : Pagination, `requests.Session` et fiches détaillées

### Corrigé TP 3.1 : Collecter les 10 pages des 500 joueurs FC 26

```python
from pathlib import Path
import time
from urllib.parse import urljoin
from bs4 import BeautifulSoup
import requests

captures = Path("donnees/velocite_france/exports/captures_fc26")
captures.mkdir(parents=True, exist_ok=True)

url = "https://fc26players.netlify.app/joueurs/page-1.html"
num, max_pages = 1, 15

with requests.Session() as session:
    session.headers.update({"User-Agent": "FC26TP/1.0"})
    while url and num <= max_pages:
        r = session.get(url, timeout=10)
        r.raise_for_status()
        (captures / f"page-{num:02d}.html").write_bytes(r.content)
        soup = BeautifulSoup(r.content, "html.parser")
        suiv = soup.select_one("a.suivant")
        url = urljoin(url, suiv["href"]) if suiv and suiv.get("href") else None
        num += 1
        time.sleep(0.1)

fichiers = sorted(captures.glob("page-*.html"))
print(f"Pages collectées : {len(fichiers)} (de {fichiers[0].name} à {fichiers[-1].name})")
```

### Corrigé TP 3.2 : Analyser hors-ligne les 500 joueurs sauvegardés

```python
from pathlib import Path
from bs4 import BeautifulSoup

captures = Path("donnees/velocite_france/exports/captures_fc26")
tous500 = []

for f_html in sorted(captures.glob("page-*.html")):
    soup = BeautifulSoup(f_html.read_bytes(), "html.parser")
    for tr in soup.select("tr.ligne-joueur"):
        lien = tr.select_one("a.lien-joueur")
        tous500.append({
            "id": tr.get("data-id"),
            "nom": lien.get_text(strip=True),
            "club": tr.get("data-club"),
            "ligue": tr.get("data-ligue"),
            "nation": tr.get("data-nation"),
            "age": int(tr.select_one(".col-age").get_text(strip=True)),
            "ovr": int(tr.select_one("em.note-ovr").get_text(strip=True)),
            "valeur_eur": convertir_valeur_eur(tr.select_one(".valeur-eur").get_text(strip=True)),
            "pepite": tr.select_one(".badge-pepite") is not None,
        })

par_ligue, par_club, par_nation = {}, {}, {}
for j in tous500:
    par_ligue[j["ligue"]] = par_ligue.get(j["ligue"], 0) + 1
    par_club[j["club"]] = par_club.get(j["club"], 0) + 1
    par_nation[j["nation"]] = par_nation.get(j["nation"], 0) + 1

print(f"Total joueurs : {len(tous500)} | Pépites : {sum(1 for j in tous500 if j['pepite'])}")
print("Top 5 ligues  :", sorted(par_ligue.items(), key=lambda x: (-x[1], x[0]))[:5])
print("Top 3 clubs   :", sorted(par_club.items(), key=lambda x: (-x[1], x[0]))[:3])
print("Top 3 nations :", sorted(par_nation.items(), key=lambda x: (-x[1], x[0]))[:3])
```

### Corrigé TP 3.3 : Consolider et exporter les 500 joueurs en CSV

```python
import csv
from pathlib import Path
import requests

sortie = Path("donnees/velocite_france/exports/fc26_500_joueurs.csv")
with sortie.open("w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter=";")
    w.writerow(["id", "nom", "club", "ligue", "nation", "age", "ovr", "valeur_eur", "pepite"])
    for j in tous500:
        w.writerow([j["id"], j["nom"], j["club"], j["ligue"], j["nation"], j["age"], j["ovr"], j["valeur_eur"] or "", j["pepite"]])

ligues_json = {l["league_name"]: l["nb_joueurs"] for l in requests.get("https://fc26players.netlify.app/api/leagues.json", timeout=10).json()["leagues"]}
coherent = (par_ligue == ligues_json)
print(f"Fichier généré : {sortie} ({len(tous500)} lignes de données)")
print("Cohérence HTML / JSON :", coherent)
```

---

## Module 4 : Limites de `requests` et DOM dynamique

### Corrigé TP 4.1 : Constater la limite de `requests` sur `/scout.html` et `/joueur/detail`

```python
from bs4 import BeautifulSoup
import requests

r_scout = requests.get("https://fc26players.netlify.app/scout.html", timeout=10)
s_scout = BeautifulSoup(r_scout.content, "html.parser")
print(f"/scout.html              -> {r_scout.status_code} | .ligne-scout : {len(s_scout.select('.ligne-scout'))} | scripts : {[s.get('src') for s in s_scout.select('script[src^=\"/assets/\"]')]}")

r_det = requests.get("https://fc26players.netlify.app/joueur/detail?id=231747", timeout=10)
s_det = BeautifulSoup(r_det.content, "html.parser")
print(f"/joueur/detail?id=231747 -> {r_det.status_code} | td[data-stat] : {len(s_det.select('td[data-stat]'))} | scripts : {[s.get('src') for s in s_det.select('script[src^=\"/assets/\"]')]}")
```

### Corrigé TP 4.2 : Investiguer `/assets/scout.js` et `/api/top500.json`

```python
import requests

r_js = requests.get("https://fc26players.netlify.app/assets/scout.js", timeout=10)
r_js.raise_for_status()
detecte = 'fetch("/api/top500.json")' in r_js.text

r_api = requests.get("https://fc26players.netlify.app/api/top500.json", timeout=10)
r_api.raise_for_status()
players = r_api.json()["players"]

print("Appel fetch('/api/top500.json') détecté :", detecte)
print("Joueurs dans l'API :", len(players))
print("500e joueur :", players[-1]["short_name"], players[-1]["overall"])
```

---

## Module 5 : Fonctionnement et prise en main de `Playwright`

### Corrigé TP 5.1 : Capturer le DOM rendu de `/scout.html`

```python
from pathlib import Path
from playwright.sync_api import sync_playwright

exports = Path("donnees/velocite_france/exports")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    context = browser.new_context(locale="fr-FR")
    page = context.new_page()

    page.goto("https://fc26players.netlify.app/scout.html", wait_until="domcontentloaded")
    lignes = page.locator("tr.ligne-scout")
    lignes.first.wait_for(state="visible", timeout=10_000)

    print("Lignes .ligne-scout visibles :", lignes.count())
    print("Compteur :", page.locator("#compteur-joueurs").inner_text())
    premier = lignes.first.locator("strong").inner_text()
    vingtieme = lignes.nth(19).locator("strong").inner_text()
    print(f"1er : {premier} | 20e : {vingtieme}")

    (exports / "fc26_scout_rendu.html").write_text(page.content(), encoding="utf-8")
    page.screenshot(path=str(exports / "fc26_scout.png"), full_page=True)
    browser.close()
```

### Corrigé TP 5.2 : Lire une fiche dynamique `/joueur/detail?id=231747` et analyser le DOM hors-ligne

```python
from pathlib import Path
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(locale="fr-FR")
    page.goto("https://fc26players.netlify.app/joueur/detail?id=231747", wait_until="domcontentloaded")
    page.locator('td[data-stat="pace"]').wait_for(state="visible", timeout=10_000)

    pac = page.locator('td[data-stat="pace"]').inner_text()
    sho = page.locator('td[data-stat="shooting"]').inner_text()
    clause = page.locator('td[data-champ="clause"]').inner_text()
    nb_traits = page.locator("ul.traits li").count()
    print(f"Fiche dynamique K. Mbappé : PAC {pac} | SHO {sho} | Clause : {clause} | {nb_traits} styles de jeu")
    browser.close()

html = Path("donnees/velocite_france/exports/fc26_scout_rendu.html").read_text(encoding="utf-8")
soup = BeautifulSoup(html, "html.parser")
notes = [int(tr.select_one("em.note-ovr").get_text(strip=True)) for tr in soup.select("tr.ligne-scout")]
print(f"Scout hors-ligne ({len(notes)} joueurs) : Note min {min(notes)} | Note max {max(notes)} | Moyenne {round(sum(notes) / len(notes), 2):.2f}")
```

---

## Module 6 : Interactions, calculs client, réseau et Codegen

### Corrigé TP 6.1 : Charger plus de joueurs et filtrer `/scout.html`

```python
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(locale="fr-FR")
    page.goto("https://fc26players.netlify.app/scout.html", wait_until="domcontentloaded")

    lignes = page.locator("tr.ligne-scout")
    lignes.first.wait_for(state="visible", timeout=10_000)

    page.locator("#btn-charger-plus").click()
    print("Après 1 clic Charger plus :", lignes.count(), "lignes visibles")

    page.get_by_label("Ligue").select_option("Ligue 1")
    page.get_by_label("Âge maximum").fill("21")

    print(f"Filtre Ligue 1 & âge <= 21 ({lignes.count()} joueurs) :")
    for i in range(lignes.count()):
        tr = lignes.nth(i)
        nom = tr.locator("strong").inner_text()
        club = tr.get_attribute("data-club")
        age = tr.locator("td").nth(3).inner_text()
        ovr = tr.locator("em.note-ovr").inner_text()
        print(f"- {nom} ({club}, {age} ans, OVR {ovr})")
    browser.close()
```

### Corrigé TP 6.2 : Piloter le comparateur par onglets sur `/duel.html`

```python
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(locale="fr-FR")
    page.goto("https://fc26players.netlify.app/duel.html", wait_until="domcontentloaded")

    page.get_by_label("Joueur A").locator('option[value="231747"]').wait_for(state="attached", timeout=10_000)
    page.get_by_label("Joueur A").select_option("231747")
    page.get_by_label("Joueur B").select_option("277643")
    page.get_by_role("button", name="Comparer les deux joueurs").click()

    page.get_by_role("tab", name="Statistiques terrain").click()
    lignes = page.locator("#tableau-duel tbody tr")
    for i in range(4):
        tr = lignes.nth(i)
        cols = [tr.locator("td").nth(c).inner_text() for c in range(4)]
        print(f"{cols[0]:16s} | {cols[1]} vs {cols[2]} | écart {cols[3]}")
    browser.close()
```

### Corrigé TP 6.3 : Extraire le Top 10 Pépites U21 (calcul côté client)

```python
import csv
from pathlib import Path
from playwright.sync_api import sync_playwright

resultats = []
with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(locale="fr-FR")
    page.goto("https://fc26players.netlify.app/duel.html", wait_until="domcontentloaded")

    page.get_by_label("Joueur A").locator("option").first.wait_for(state="attached", timeout=10_000)
    page.locator("#btn-pepites").click()
    lignes = page.locator("#table-pepites tbody tr")
    lignes.first.wait_for(state="visible", timeout=10_000)

    for i in range(lignes.count()):
        tr = lignes.nth(i)
        cols = [tr.locator("td").nth(c).inner_text() for c in range(6)]
        resultats.append(cols)
    browser.close()

sortie = Path("donnees/velocite_france/exports/fc26_top10_pepites.csv")
with sortie.open("w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter=";")
    w.writerow(["rang", "nom", "club", "age", "progression", "score_pepite"])
    w.writerows(resultats)

for r in resultats[:5]:
    print(r)
```
