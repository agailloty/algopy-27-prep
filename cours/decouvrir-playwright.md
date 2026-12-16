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
    max-height: 400px;
    object-fit: contain;
    border: 1px solid #d5dfeb;
    border-radius: 6px;
  }
  section.compact { font-size: 23px; }
  section.compact pre { font-size: 0.84em; line-height: 1.12; }
  section::after { color: #52657a; font-size: 0.55em; }
---

# Automatiser un navigateur

## Découvrir Playwright avec SoFIFA

Naviguer et enregistrer les pages, puis les analyser avec **BeautifulSoup**.

Suite du cours [Découvrir le web scraping](./decouvrir-webscraping.md).

---

## Requests : utile, mais pas un navigateur

`requests.get(url)` reçoit une réponse HTTP ; BeautifulSoup analyse son contenu.

- C'est souvent **rapide et suffisant** pour une page HTML ou une API.
- Requests n'exécute pas le JavaScript qui peut modifier la page après son chargement.
- Il ne clique pas sur les filtres et ne reproduit pas tout seul les interactions d'une interface.
- Si les données arrivent par une API autorisée, Requests peut aussi les récupérer directement.

Avant de choisir un outil, comparez le HTML reçu à ce que le navigateur affiche.

---

## Pourquoi piloter un navigateur ?

Un navigateur peut exécuter JavaScript et afficher le **DOM**, l'arbre de la page après d'éventuelles modifications.

Playwright peut notamment :

- ouvrir une page et attendre l'apparition d'un élément ;
- remplir un champ, choisir un filtre ou cliquer sur un lien ;
- suivre un parcours de pagination et sauvegarder le DOM obtenu ;
- prendre des captures d'écran pour comprendre le résultat.

Ce n'est pas forcément plus simple : un navigateur consomme davantage de ressources et les interfaces peuvent changer.

---

## D'où vient Playwright ?

- Projet **open source** développé par Microsoft, conçu notamment pour les tests web de bout en bout.
- Il pilote les moteurs **Chromium, Firefox et WebKit** avec une API commune.
- Il existe pour plusieurs langages, dont **Python** ; nous utiliserons son API synchrone.
- Son usage dépasse les tests : il peut aussi automatiser des interactions autorisées dans une application web.

Sources : [projet Playwright](https://github.com/microsoft/playwright) et [documentation Python](https://playwright.dev/python/docs/intro).

---

## Comment cela fonctionne ?

1. Python démarre Playwright et lance un navigateur.
2. Le navigateur ouvre une **page** et exécute son JavaScript.
3. Le script repère les éléments avec des **locators**.
4. Playwright attend les conditions nécessaires pour certaines actions, puis agit.
5. `page.content()` fournit le HTML sérialisé du DOM courant.

La page peut encore évoluer après un simple chargement : on attend l'élément utile avant de l'enregistrer.

---

## Installer les outils avec uv

Dans un terminal ouvert à la racine du dépôt :

```bash
uv run --no-project --with playwright python -m playwright install chromium
```

Cette commande installe le navigateur Chromium utilisé par Playwright. Ensuite :

```bash
uv run --no-project --with playwright python sauvegarder_pages.py
uv run --no-project --with beautifulsoup4 python analyser_pages.py
```

Les scripts seront créés dans les diapositives suivantes. Après une mise à jour de Playwright, l'installation du navigateur peut être à refaire.

---

<!-- _class: capture -->

## Notre exemple : les joueurs SoFIFA

![Capture de SoFIFA avec ses filtres et son tableau de joueurs](./assets/webscraping/sofifa-page.png)

Le tableau et ses filtres servent de fil conducteur. Le site et ses réponses peuvent évoluer.

---

<!-- _class: capture -->

## Trouver la page suivante

![Capture du lien Suivant en bas du tableau SoFIFA](./assets/playwright/sofifa-pagination.png)

Sur la page observée, ce lien pointe vers `/?offset=75`. Dans notre exemple, nous suivrons son `href` plutôt que de fabriquer les adresses.

Requests pourrait aussi suivre un tel lien : la pagination seule ne nécessite pas Playwright.

---

## Deux étapes séparées

**1 · Collecte**, avec Playwright, si le site l'autorise :

`page 1 → page-01.html` puis `page 2 → page-02.html`

**2 · Analyse**, avec BeautifulSoup :

`fichiers HTML → lignes du tableau → liste de joueurs`

On peut recommencer l'analyse sans recharger le site. Les copies figent le contenu observé, pas l'état complet du navigateur.

---

## Avant toute collecte

- Vérifiez les conditions d'utilisation, `robots.txt` et les règles applicables ; utilisez une API officielle si elle est appropriée.
- Limitez les requêtes et le volume. Le navigateur peut aussi charger des images et d'autres ressources.
- Si l'accès est refusé, si un CAPTCHA ou une vérification de sécurité apparaît, **arrêtez** : ne contournez pas la protection.
- Les fichiers enregistrés peuvent contenir des données personnelles ou des jetons : vérifiez-les avant de les partager.

Si l'accès automatisé à SoFIFA n'est pas autorisé ou échoue, utilisez la copie locale fournie dans le cours précédent.

---

## Un premier navigateur

```python
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    navigateur = p.chromium.launch(headless=False)
    page = navigateur.new_page(locale="fr-FR")
    page.goto("https://sofifa.com/", wait_until="domcontentloaded")
    print(page.title())
    navigateur.close()
```

`headless=False` affiche la fenêtre ; `True` lance le navigateur sans fenêtre. Un accès refusé ou une page de vérification reste possible dans les deux cas.

---

## Cibler et attendre un élément

```python
ligne = page.locator("table tbody tr").first
ligne.wait_for(state="visible", timeout=10_000)
print(ligne.inner_text())
```

Un **locator** décrit comment retrouver un élément dans le DOM.

Ici, on attend jusqu'à 10 secondes qu'une première ligne soit visible : l'échec produit une erreur au lieu d'enregistrer silencieusement une page vide ou une page de blocage.

---

## Naviguer avec un lien

Sur la page française observée :

```python
suivant = page.get_by_role("link", name="Suivant", exact=True)
print(suivant.get_attribute("href"))  # par exemple /?offset=75
```

`get_by_role()` cherche un élément par son rôle accessible et son nom. On peut utiliser `suivant.click()` pour reproduire le clic ; notre script complet utilise son adresse pour ouvrir chaque page explicitement.

Le texte ou la structure peuvent changer selon la langue et la version du site.

---

<!-- _class: compact -->

## Étape 1 · Sauvegarder les pages · 1/2

Créez `sauvegarder_pages.py` à la racine du dépôt. Copiez les deux parties à la suite.

```python
from pathlib import Path
from urllib.parse import urljoin
from playwright.sync_api import sync_playwright

dossier = Path("captures_sofifa")
dossier.mkdir()  # Échoue s'il existe déjà : aucune capture écrasée.
url = "https://sofifa.com/"

with sync_playwright() as p:
    navigateur = p.chromium.launch(headless=False)
    page = navigateur.new_page(locale="fr-FR")
    for numero in range(1, 3):  # Au maximum deux pages.
        reponse = page.goto(url, wait_until="domcontentloaded", timeout=20_000)
        if reponse is None or reponse.status >= 400:
            raise RuntimeError(f"Chargement refusé ou en erreur : {url}")
        page.locator("table tbody tr").first.wait_for(
            state="visible", timeout=10_000
        )
```

La collecte n'est à lancer que si elle est autorisée par le site.

---

<!-- _class: compact -->

## Étape 1 · Sauvegarder les pages · 2/2

Ajoutez la suite en conservant l'indentation de la boucle :

```python
        fichier = dossier / f"page-{numero:02d}.html"
        fichier.write_text(page.content(), encoding="utf-8")
        print("Page enregistrée :", fichier)
        if numero == 2:
            break
        suivant = page.get_by_role("link", name="Suivant", exact=True)
        if suivant.count() == 0:
            print("Lien Suivant absent : fin de liste ou page modifiée.")
            break
        href = suivant.get_attribute("href")
        if not href:
            raise ValueError("Le lien Suivant n'a pas d'adresse.")
        url = urljoin(page.url, href)
    navigateur.close()
```

Exécutez la commande d'installation puis celle de `sauvegarder_pages.py`. En cas d'échec, le dossier créé peut rester vide ou incomplet : choisissez un nouveau dossier avant de réessayer.

---

## Que sauvegarde-t-on ?

`page.content()` sérialise le **DOM au moment de l'appel**, après l'attente de la ligne.

- Ce n'est pas nécessairement la réponse HTTP initiale utilisée par Requests.
- Les données ajoutées **plus tard** peuvent encore manquer.
- Le fichier n'embarque pas automatiquement les images ou feuilles de style et ne reproduit pas l'état JavaScript complet.
- `headless=False` ne garantit ni l'accès au site, ni l'absence de blocage.

Le script reste volontairement limité à deux pages et ne prétend pas télécharger tout le catalogue.

---

<!-- _class: compact -->

## Étape 2 · Analyser les fichiers · 1/2

Créez `analyser_pages.py` à la racine du dépôt, puis copiez les deux parties à la suite :

```python
from pathlib import Path
from bs4 import BeautifulSoup

fichiers = sorted(Path("captures_sofifa").glob("page-*.html"))
if not fichiers:
    raise ValueError("Aucune page HTML trouvée dans captures_sofifa.")

joueurs = []
for fichier in fichiers:
    html = fichier.read_text(encoding="utf-8")
    soup = BeautifulSoup(html, "html.parser")
    lignes = soup.select("table tbody tr")
    if not lignes:
        raise ValueError(f"Aucune ligne de joueur dans {fichier}.")
    print(fichier.name, ":", len(lignes), "lignes")
```

Les fichiers sont lus localement : aucun navigateur ni accès réseau n'est nécessaire.

---

<!-- _class: compact -->

## Étape 2 · Analyser les fichiers · 2/2

Ajoutez la suite en conservant l'indentation :

```python
    for ligne in lignes:
        nom = ligne.select_one('a[href^="/player/"]')
        note = ligne.select_one('td[data-col="oa"] em')
        if nom is None or note is None:
            raise ValueError(f"Nom ou note manquant dans {fichier}.")
        joueurs.append({
            "nom": nom.get_text(strip=True),
            "note": int(note.get_text(strip=True)),
        })

print("Total :", len(joueurs), "joueurs")
for joueur in joueurs[:3]:
    print(joueur)
```

Le sélecteur de la note cible `em` pour exclure une éventuelle variation comme `+1`.

---

## Essayer l'analyse sans accès au site

Si la collecte n'est pas possible, créez un **nouveau** dossier `captures_sofifa`, puis placez-y une copie de [sofifa-joueurs.html](./donnees-webscraping/sofifa-joueurs.html) sous le nom `page-01.html`.

Depuis la racine du dépôt, sur macOS ou Linux :

```bash
mkdir captures_sofifa && \
  cp cours/donnees-webscraping/sofifa-joueurs.html captures_sofifa/page-01.html && \
  uv run --no-project --with beautifulsoup4 python analyser_pages.py
```

Cette copie nettoyée donne **75 joueurs**. Elle ne permet pas de tester la pagination : elle ne contient qu'une page.

---

## Générer du code avec Codegen

Playwright peut enregistrer des interactions et proposer du code Python :

```bash
uv run --no-project --with playwright python -m playwright codegen \
  --target python https://sofifa.com/
```

Deux fenêtres s'ouvrent : le **navigateur** et l'**inspecteur Playwright**. Dans le navigateur, effectuez les actions autorisées ; l'inspecteur affiche le code produit, que vous pouvez copier.

Une vérification de sécurité ou un refus d'accès reste une raison d'arrêter, y compris avec Codegen.

---

## Que fait Codegen, et que ne fait-il pas ?

- Il propose des locators et du code pour les actions réalisées : clics, saisies, etc.
- Il privilégie notamment les rôles, les textes et les identifiants de test.
- Il ne sait pas automatiquement quelles données sauvegarder ni comment organiser notre analyse avec BeautifulSoup.
- Relisez et adaptez le code : attentes, erreurs, limite de pagination et protection des données restent à votre charge.
- La langue ou l'interface peut changer : un locator enregistré aujourd'hui peut ne plus fonctionner demain.

[Documentation officielle de Codegen](https://playwright.dev/python/docs/codegen)

---

## Choisir le bon outil

| Situation | Point de départ |
| :--- | :--- |
| API ou HTML disponibles directement | Requests, puis BeautifulSoup si nécessaire |
| Interface dynamique ou parcours interactif autorisés | Playwright, éventuellement suivi de BeautifulSoup |
| Analyse reproductible sans réseau | Fichiers HTML locaux, puis BeautifulSoup |

Les outils sont **complémentaires** : utilisez le plus simple qui répond au besoin et respectez toujours les règles du site.

---

## À vous de jouer

1. Analysez la copie locale et affichez les cinq premières notes.
2. Ajoutez l'âge, ciblé par `td[data-col="ae"]`, à chaque dictionnaire.
3. Expliquez pourquoi `page.content()` peut différer de `requests.get(...).text`.
4. Dans un environnement autorisé, enregistrez une action avec Codegen et identifiez le locator proposé.

Pour aller plus loin : [bibliothèque Playwright Python](https://playwright.dev/python/docs/library) et [locators](https://playwright.dev/python/docs/locators).
