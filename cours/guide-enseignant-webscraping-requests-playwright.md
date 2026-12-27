# Guide de l'enseignant — Web scraping avec Python (`requests`, `BeautifulSoup`, `Playwright`)

Ce document accompagne le diaporama [webscraping-requests-playwright.md](./webscraping-requests-playwright.md). Il rassemble :

- la procédure de lancement du serveur local **CycleMarché** ;
- des repères d'animation et les erreurs fréquentes par module ;
- **les corrigés Python complets de tous les travaux pratiques** (Modules 1 à 6).

---

## Préparation de la séance

### 1. Lancer le serveur local CycleMarché

Ouvrez un terminal à la racine du dépôt et lancez :

```bash
python3 donnees/cyclemarche_site/lancer_serveur.py
```

Le site est accessible sur `http://127.0.0.1:8765` (aucune dépendance externe, 100 % hors-ligne). Si besoin de régénérer les pages statiques :

```bash
python3 donnees/cyclemarche_site/generer_site.py
```

### 2. Exécuter les scripts avec `uv`

- **Modules 1 à 4 (`requests` + `beautifulsoup4`)** :
  ```bash
  uv run --no-project --with requests --with beautifulsoup4 python mon_script.py
  ```
- **Modules 5 et 6 (`playwright` + `beautifulsoup4`)** :
  ```bash
  uv run --no-project --with playwright python -m playwright install chromium
  uv run --no-project --with playwright --with beautifulsoup4 python mon_script_pw.py
  ```

---

## Module 1 : Protocole HTTP et bibliothèque `requests`

### Repères d'animation
- Montrez le terminal du serveur local en parallèle : chaque appel `requests.get()` affiche une ligne de log (`GET /catalogue.html 200`, `GET /page-inexistante 404`, `GET /export-partenaire 403`). Cela rend le protocole HTTP immédiatement concret.
- Insistez sur la différence entre `reponse.content` (octets bruts pour `write_bytes` et `BeautifulSoup`) et `reponse.json()` (dictionnaire Python natif).

### Corrigé TP 1.1 : Contrôler les statuts HTTP et `robots.txt`

```python
import requests

base_url = "http://127.0.0.1:8765"

for chemin in ["/robots.txt", "/", "/page-inexistante"]:
    r = requests.get(f"{base_url}{chemin}", timeout=5)
    ct = r.headers.get("Content-Type", "")
    try:
        r.raise_for_status()
        etat = "OK"
    except requests.HTTPError:
        etat = f"HTTPError ({r.status_code})"
    print(f"{chemin:18s} -> {r.status_code} | {ct} | {etat}")
```

### Corrigé TP 1.2 : Sauvegarder le HTML brut de `/catalogue.html`

```python
from pathlib import Path
import requests

r = requests.get("http://127.0.0.1:8765/catalogue.html", timeout=5)
r.raise_for_status()

sortie = Path("donnees/velocite_france/exports/catalogue_p1.html")
sortie.write_bytes(r.content)

print(f"Code HTTP : {r.status_code} | Type : {r.headers.get('Content-Type')} | Taille : {len(r.content)} octets")
print(f"Fichier enregistré : {sortie}")
```

### Corrigé TP 1.3 : Interroger l'API JSON avec `params`

```python
import requests

r = requests.get(
    "http://127.0.0.1:8765/api/produits",
    params={"categorie": "VAE", "en_stock": "oui"},
    timeout=5,
)
r.raise_for_status()
donnees = r.json()

print("URL :", r.url)
print("Total VAE en stock :", donnees["total"])
print("Modèles :", [p["nom"] for p in donnees["produits"]])
```

### Corrigé TP 1.4 : Observer un code `403` et envoyer un en-tête `headers`

```python
import requests

url = "http://127.0.0.1:8765/export-partenaire"

r_refus = requests.get(url, timeout=5)
print("Sans en-tête :", r_refus.status_code, "->", r_refus.json())

r_ok = requests.get(url, headers={"X-Partenaire": "velocite"}, timeout=5)
print("Avec en-tête :", r_ok.status_code, "->", r_ok.json())
```

---

## Module 2 : HTML, sélecteurs CSS et `BeautifulSoup`

### Repères d'animation
- Faites ouvrir `http://127.0.0.1:8765/catalogue.html` dans le navigateur avec `F12` (Inspecter) pour montrer `.prix-barre`, `.prix-actuel` et `.badge-promo` avant de lancer le TP 2.2.
- **Erreur fréquente :** oublier de tester `if note_el is not None:` sur `Casque Urbain LED` au TP 2.3 (`AttributeError: 'NoneType' object has no attribute 'get_text'`).

### Corrigé TP 2.1 : Inspecter le DOM de `/catalogue.html`

```python
from pathlib import Path
from urllib.parse import urljoin
from bs4 import BeautifulSoup

html = Path("donnees/velocite_france/exports/catalogue_p1.html").read_bytes()
soup = BeautifulSoup(html, "html.parser")
fiches = soup.select("article.produit")

f0 = fiches[0]
lien = f0.select_one("h2 a")
marque = f0.select_one(".marque").get_text(strip=True)

print("Titre :", soup.title.get_text(strip=True))
print("Fiches trouvées :", len(fiches))
print(f"1re fiche : {lien.get_text(strip=True)} | {marque} | {f0.get('data-sku')} | {f0.get('data-categorie')}")
print("URL fiche :", urljoin("http://127.0.0.1:8765/", lien["href"]))
```

### Corrigé TP 2.2 : Extraire et convertir les prix actuels

```python
from pathlib import Path
from bs4 import BeautifulSoup


def nettoyer_prix(texte):
    """Convertit un prix formaté en français ('1 680,00 €') en float."""
    propre = texte.replace("€", "").replace("\xa0", "").replace(" ", "").replace(",", ".").strip()
    return float(propre)


soup = BeautifulSoup(Path("donnees/velocite_france/exports/catalogue_p1.html").read_bytes(), "html.parser")
for fiche in soup.select("article.produit"):
    nom = fiche.select_one("h2 a").get_text(strip=True)
    prix = nettoyer_prix(fiche.select_one(".prix-actuel").get_text(strip=True))
    print(f"{nom:26s} -> {prix:.2f} EUR")
```

### Corrigé TP 2.3 : Gérer les champs optionnels

```python
from pathlib import Path
from bs4 import BeautifulSoup

soup = BeautifulSoup(Path("donnees/velocite_france/exports/catalogue_p1.html").read_bytes(), "html.parser")
produits_p1 = []

for fiche in soup.select("article.produit"):
    promo_el = fiche.select_one(".badge-promo")
    note_el = fiche.select_one(".note-client")
    note = None
    if note_el is not None:
        note = float(note_el.get_text(strip=True).split(":")[1].split("/")[0].strip())

    produits_p1.append({
        "sku": fiche.get("data-sku"),
        "nom": fiche.select_one("h2 a").get_text(strip=True),
        "categorie": fiche.get("data-categorie"),
        "prix_ttc": nettoyer_prix(fiche.select_one(".prix-actuel").get_text(strip=True)),
        "stock": fiche.select_one(".stock").get_text(strip=True),
        "promo": promo_el.get_text(strip=True) if promo_el is not None else None,
        "note": note,
    })

nb_promos = sum(1 for p in produits_p1 if p["promo"] is not None)
nb_notes = sum(1 for p in produits_p1 if p["note"] is not None)
print(f"Produits en promo : {nb_promos} / {len(produits_p1)}")
print(f"Produits notés    : {nb_notes} / {len(produits_p1)}")
print("Notes extraites   :", [p["note"] for p in produits_p1])
```

### Corrigé TP 2.4 : Exporter la page 1 en CSV

```python
import csv
from pathlib import Path

sortie = Path("donnees/velocite_france/exports/veille_page1.csv")
with sortie.open("w", encoding="utf-8", newline="") as f:
    ecrivain = csv.writer(f, delimiter=";")
    ecrivain.writerow(["sku", "nom", "categorie", "prix_ttc", "stock", "promo"])
    for p in produits_p1:
        ecrivain.writerow([p["sku"], p["nom"], p["categorie"], f"{p['prix_ttc']:.2f}", p["stock"], p["promo"] or ""])

print(sortie.read_text(encoding="utf-8"))
```

---

## Module 3 : Pagination, `requests.Session` et séparation collecte / analyse

### Repères d'animation
- Soulignez au TP 3.1 et TP 3.2 l'intérêt de séparer la collecte et l'analyse : une fois `page-01.html` à `page-03.html` enregistrées, le TP 3.2 et le TP 3.4 ne font plus aucun appel réseau.
- Le TP 3.4 relie directement le cours Web Scraping au cours Fondamentaux (catalogue `donnees/velocite_france/referentiel/catalogue.csv`).

### Corrigé TP 3.1 : Collecter les 3 pages du catalogue avec `Session`

```python
from pathlib import Path
from urllib.parse import urljoin
from bs4 import BeautifulSoup
import requests

captures_dir = Path("donnees/velocite_france/exports/captures_cyclemarche")
captures_dir.mkdir(parents=True, exist_ok=True)

url = "http://127.0.0.1:8765/catalogue.html"
num = 1
max_pages = 10

with requests.Session() as session:
    session.headers.update({"User-Agent": "VelociteVeille/1.0"})
    while url and num <= max_pages:
        r = session.get(url, timeout=5)
        r.raise_for_status()
        (captures_dir / f"page-{num:02d}.html").write_bytes(r.content)
        soup = BeautifulSoup(r.content, "html.parser")
        suiv = soup.select_one("a.suivant")
        url = urljoin(url, suiv["href"]) if suiv and suiv.get("href") else None
        num += 1

fichiers = sorted(captures_dir.glob("page-*.html"))
print(f"Pages sauvegardées ({len(fichiers)}) : {[f.name for f in fichiers]}")
```

### Corrigé TP 3.2 : Analyser hors-ligne les 3 pages sauvegardées

```python
from pathlib import Path
from bs4 import BeautifulSoup

captures_dir = Path("donnees/velocite_france/exports/captures_cyclemarche")
tous_produits = []

for f_html in sorted(captures_dir.glob("page-*.html")):
    soup = BeautifulSoup(f_html.read_bytes(), "html.parser")
    for fiche in soup.select("article.produit"):
        lien = fiche.select_one("h2 a")
        tous_produits.append({
            "sku": fiche.get("data-sku"),
            "nom": lien.get_text(strip=True),
            "categorie": fiche.get("data-categorie"),
            "prix_ttc": nettoyer_prix(fiche.select_one(".prix-actuel").get_text(strip=True)),
            "stock": fiche.select_one(".stock").get_text(strip=True),
            "href": lien["href"],
        })

par_cat = {}
par_stock = {}
for p in tous_produits:
    par_cat[p["categorie"]] = par_cat.get(p["categorie"], 0) + 1
    par_stock[p["stock"]] = par_stock.get(p["stock"], 0) + 1

print("Total produits :", len(tous_produits))
print("Par catégorie  :", par_cat)
print("Disponibilité  :", par_stock)
```

### Corrigé TP 3.3 : Enrichir les 5 VAE depuis leurs fiches détaillées

```python
import time
from urllib.parse import urljoin
from bs4 import BeautifulSoup
import requests

vaes = [p for p in tous_produits if p["categorie"] == "VAE"]
specs_vae = []

with requests.Session() as session:
    session.headers.update({"User-Agent": "VelociteVeille/1.0"})
    for vae in vaes:
        url = urljoin("http://127.0.0.1:8765/", vae["href"])
        r = session.get(url, timeout=5)
        r.raise_for_status()
        s = BeautifulSoup(r.content, "html.parser")
        poids = float(s.select_one('td[data-spec="poids"]').get_text(strip=True).replace("kg", "").strip())
        autonomie = int(s.select_one('td[data-spec="autonomie"]').get_text(strip=True).replace("km", "").strip())
        specs_vae.append((vae["nom"], poids, autonomie))
        time.sleep(0.05)

for nom, poids, auto in specs_vae:
    print(f"{nom:28s} | {poids:4.1f} kg | {auto} km")
print("Meilleure autonomie :", max(specs_vae, key=lambda x: x[2]))
print("Plus léger          :", min(specs_vae, key=lambda x: x[1]))
```

### Corrigé TP 3.4 : Comparer les prix CycleMarché au catalogue VéloCité France

```python
import csv
from pathlib import Path

catalogue_velocite = {}
with Path("donnees/velocite_france/referentiel/catalogue.csv").open(encoding="utf-8", newline="") as f:
    for row in csv.DictReader(f, delimiter=";"):
        catalogue_velocite[row["sku"]] = round(float(row["prix_ht"]) * (1 + int(row["tva_pct"]) / 100), 2)

ecarts = []
for p in tous_produits:
    sku = p["sku"]
    if sku in catalogue_velocite:
        prix_vel = catalogue_velocite[sku]
        ecart = round(p["prix_ttc"] - prix_vel, 2)
        ecarts.append((sku, p["nom"], prix_vel, p["prix_ttc"], ecart))

vel_moins_cher = sum(1 for e in ecarts if e[4] > 0)
cm_moins_cher = sum(1 for e in ecarts if e[4] < 0)
top_vel = max(ecarts, key=lambda e: e[4])
top_cm = min(ecarts, key=lambda e: e[4])

print(f"SKU communs : {len(ecarts)} | VéloCité moins cher : {vel_moins_cher} | CycleMarché moins cher : {cm_moins_cher}")
print(f"Plus gros avantage VéloCité    : {top_vel[0]} ({top_vel[2]:.2f} € vs {top_vel[3]:.2f} €, écart {top_vel[4]:+.2f} €)")
print(f"Plus gros avantage CycleMarché : {top_cm[0]} ({top_cm[2]:.2f} € vs {top_cm[3]:.2f} €, écart {top_cm[4]:+.2f} €)")
```

---

## Module 4 : Limites de `requests` et passage au DOM dynamique

### Repères d'animation
- Faites ouvrir `http://127.0.0.1:8765/offres-dynamiques.html` dans un navigateur en parallèle du TP 4.1 : les étudiants voient 6 cartes à l'écran, alors que `requests` renvoie `0` carte ! C'est la démonstration la plus parlante de la différence entre HTML brut et DOM exécuté.

### Corrigé TP 4.1 : Constater la limite de `requests`

```python
from bs4 import BeautifulSoup
import requests

r = requests.get("http://127.0.0.1:8765/offres-dynamiques.html", timeout=5)
soup = BeautifulSoup(r.content, "html.parser")

print("Code HTTP :", r.status_code)
print("Cartes .offre-card trouvées par requests :", len(soup.select(".offre-card")))
print("Contenu de #liste-offres :", soup.select_one("#liste-offres").get_text(strip=True))
print("Scripts chargés :", [s.get("src") for s in soup.select("script[src]")])
```

### Corrigé TP 4.2 : Inspecter le script JS et interroger l'API

```python
import requests

r_js = requests.get("http://127.0.0.1:8765/assets/offres.js", timeout=5)
r_js.raise_for_status()
detecte = 'fetch("/api/offres.json")' in r_js.text

r_api = requests.get("http://127.0.0.1:8765/api/offres.json", timeout=5)
r_api.raise_for_status()
offres = r_api.json()["offres"]
o0 = offres[0]

print("Appel fetch('/api/offres.json') détecté :", detecte)
print("Nombre d'offres dans l'API :", len(offres))
print(f"Première offre : {o0['id']} — {o0['titre']} ({o0['prix_ttc']:.2f} EUR)")
```

---

## Module 5 : Fonctionnement et prise en main de `Playwright`

### Repères d'animation
- Faites exécuter le TP 5.1 une première fois avec `headless=False` pour que la classe voie la fenêtre Chromium s'ouvrir, afficher *"Chargement des offres en cours..."* pendant 250 ms, puis injecter les 6 cartes.
- Montrez ensuite ce qui se passe si l'on retire `.wait_for(state="visible")` : `cartes.count()` renvoie `0` trop tôt !

### Corrigé TP 5.1 et TP 5.2 : Capturer le DOM rendu, lire via Locators et capturer l'écran

```python
from pathlib import Path
from playwright.sync_api import sync_playwright

exports = Path("donnees/velocite_france/exports")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    context = browser.new_context(locale="fr-FR")
    page = context.new_page()

    page.goto("http://127.0.0.1:8765/offres-dynamiques.html", wait_until="domcontentloaded")
    cartes = page.locator(".offre-card")
    cartes.first.wait_for(state="visible", timeout=10_000)

    print("Cartes .offre-card visibles :", cartes.count())
    print("Compteur :", page.locator("#compteur-offres").inner_text())

    # TP 5.1 : sauvegarde du DOM rendu
    dom_path = exports / "offres_rendues.html"
    dom_path.write_text(page.content(), encoding="utf-8")
    print("DOM sauvegardé :", dom_path)

    # TP 5.2 : lecture via les locators et capture d'écran
    for i in range(cartes.count()):
        carte = cartes.nth(i)
        oid = carte.get_attribute("data-id")
        titre = carte.locator("h3").inner_text()
        prix = carte.locator(".prix-actuel").inner_text()
        print(f"{oid} | {titre:38s} | {prix}")

    page.screenshot(path=str(exports / "offres_page.png"), full_page=True)
    browser.close()
```

### Corrigé TP 5.3 : Analyser hors-ligne `exports/offres_rendues.html`

```python
from pathlib import Path
from bs4 import BeautifulSoup

html = Path("donnees/velocite_france/exports/offres_rendues.html").read_text(encoding="utf-8")
soup = BeautifulSoup(html, "html.parser")
cartes = soup.select(".offre-card")
prix = [nettoyer_prix(c.select_one(".prix-actuel").get_text(strip=True)) for c in cartes]

print("Offres analysées hors-ligne :", len(prix))
print(f"Prix min : {min(prix):.2f} EUR | Prix max : {max(prix):.2f} EUR | Moyenne : {round(sum(prix) / len(prix), 2):.2f} EUR")
```

---

## Module 6 : Interactions, interception réseau et Codegen

### Repères d'animation
- Faites une démonstration en direct de `playwright codegen` sur `http://127.0.0.1:8765/offres-dynamiques.html` : cliquez sur le menu *Catégorie*, saisissez *"Lyon"* dans le champ de recherche, puis cliquez sur *"Charger plus d'offres"* et commentez les `get_by_label` / `get_by_role` générés.

### Corrigé TP 6.1 : Cliquer sur « Charger plus d'offres »

```python
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(locale="fr-FR")
    page.goto("http://127.0.0.1:8765/offres-dynamiques.html", wait_until="domcontentloaded")

    cartes = page.locator(".offre-card")
    cartes.first.wait_for(state="visible", timeout=10_000)
    print("Avant clic :", cartes.count(), "cartes")

    btn = page.locator("#btn-charger-plus")
    while btn.is_visible() and not btn.is_disabled():
        btn.click()

    print("Après clic :", cartes.count(), "cartes")
    print("Compteur   :", page.locator("#compteur-offres").inner_text())
    print(f"Bouton     : {btn.inner_text()} (désactivé : {btn.is_disabled()})")
    browser.close()
```

### Corrigé TP 6.2 : Filtrer par catégorie et recherche

```python
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(locale="fr-FR")
    page.goto("http://127.0.0.1:8765/offres-dynamiques.html", wait_until="domcontentloaded")

    cartes = page.locator(".offre-card")
    cartes.first.wait_for(state="visible", timeout=10_000)

    page.get_by_label("Catégorie").select_option("VAE")
    ids_vae = [cartes.nth(i).get_attribute("data-id") for i in range(cartes.count())]
    print(f"Après filtre Catégorie = 'VAE' : {len(ids_vae)} offres -> {ids_vae}")

    page.get_by_label("Rechercher un modèle").fill("Lyon")
    carte = cartes.first
    print(
        f"Après recherche = 'Lyon'       : {cartes.count()} offre  -> "
        f"{carte.get_attribute('data-id')} | {carte.locator('h3').inner_text()} | "
        f"{carte.locator('.prix-actuel').inner_text()}"
    )
    browser.close()
```

### Corrigé TP 6.3 : Intercepter `/api/offres.json` et exporter les offres VAE

```python
import csv
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(locale="fr-FR")

    with page.expect_response("**/api/offres.json") as rep_info:
        page.goto("http://127.0.0.1:8765/offres-dynamiques.html", wait_until="domcontentloaded")

    offres = rep_info.value.json()["offres"]
    browser.close()

offres_vae = [o for o in offres if o["categorie"] == "VAE"]
sortie = Path("donnees/velocite_france/exports/offres_vae.csv")
with sortie.open("w", encoding="utf-8", newline="") as f:
    ecrivain = csv.writer(f, delimiter=";")
    ecrivain.writerow(["id", "titre", "prix_ttc", "remise_pct", "ville"])
    for o in offres_vae:
        ecrivain.writerow([o["id"], o["titre"], f"{o['prix_ttc']:.2f}", o["remise_pct"], o["ville"]])

print(sortie.read_text(encoding="utf-8"))
```
