---
marp: false
theme: default
size: 16:9
paginate: true
style: |
  section {
    background: #fdfeff;
    color: #17233a;
    font-family: Arial, sans-serif;
    font-size: 34px;
    line-height: 1.1;
    padding: 35px 45px;
  }
  h1, h2 {
    color: #12355b;
  }
  h1 {
    font-size: 1.7em;
  }
  h2 {
    font-size: 1.25em;
  }
  strong {
    color: #075985;
  }
  code {
    font-size: 0.82em;
  }
  pre {
    background: #e8eef5;
    border-radius: 10px;
    padding: 14px 20px;
  }
  section::after {
    color: #52657a;
    font-size: 0.52em;
  }
  .logos {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 55px;
    margin-top: 35px;
  }
  .logo {
    width: 115px;
    height: 115px;
    object-fit: contain;
  }
  .logo-small {
    width: 72px;
    height: 72px;
    object-fit: contain;
  }
  .columns {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 45px;
    align-items: start;
  }
  .card {
    background: #ffffff;
    border: 2px solid #dbe5ef;
    border-radius: 14px;
    padding: 22px 25px;
  }
  .card h3 {
    color: #075985;
    margin-top: 0;
  }
  .center {
    text-align: center;
  }
---

# Python uv et VS Code

## Installer un environnement de travail reproductible

<div class="logos">
  <img class="logo" src="./assets/python-logo.svg">
  <img class="logo" src="./assets/uv-logo.svg">
  <img class="logo" src="./assets/vscode-logo.png">
</div>

---

## Deux façons de gérer Python

<div class="columns">
<div class="card">
<img class="logo-small" src="./assets/python-logo.svg">

### Installation directe

Une version Python par exécutable

Les packages sont partagés

Les projets peuvent entrer en conflit

Il faut créer les environnements virtuels

Il faut penser à les activer
</div>
<div class="card">
<img class="logo-small" src="./assets/uv-logo.svg">

### Installation avec uv

Python est installé par projet

Chaque projet reste isolé

Les packages sont gérés automatiquement

Aucune activation manuelle

Un seul outil suffit
</div>
</div>

---

## uv est la solution à adopter

<div class="columns">
<div>

uv installe Python

uv crée le projet

uv crée son environnement virtuel

uv installe les packages

uv exécute le programme

`pyproject.toml` décrit les dépendances

</div>
<div>

```bash
uv init analyse-donnees
cd analyse-donnees
uv add pandas
uv run python main.py
```

```bash
uv sync
```

`.python-version` fixe Python

`uv.lock` fixe les packages

Une autre machine recrée le même projet
</div>
</div>

---

## Notre éditeur sera VS Code

<div class="columns">
<div class="card center">
<img class="logo" src="./assets/vscode-logo.png">

### VS Code

Projets et dossiers

Terminal intégré

Débogage

Complétion du code

Git intégré
</div>
<div class="card center">
<img class="logo" src="./assets/jupyter-logo.svg">

### Jupyter

Idéal pour explorer des données

Cellules exécutables séparément

Résultats visibles sous chaque cellule

Moins adapté à un projet complet
</div>
</div>

VS Code convient aux programmes du cours et ouvre aussi les notebooks

---

## VS Code fonctionne avec Python et uv

<div class="logos">
  <img class="logo" src="./assets/vscode-logo.png">
  <img class="logo" src="./assets/python-logo.svg">
  <img class="logo" src="./assets/uv-logo.svg">
</div>

L extension Python apporte la complétion et le débogage

VS Code détecte le dossier `.venv`

Le terminal intégré lance les commandes uv

Le projet entier reste dans un même espace

---

## Installer VS Code

Télécharger VS Code depuis code.visualstudio.com

Sous Windows choisir **User Installer**

Cette version ne demande pas les droits administrateur

Ouvrir ensuite VS Code

Installer l extension **Python** de Microsoft

Le composant Pylance est ajouté automatiquement

---

## Installer uv

### macOS ou Linux

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Windows PowerShell

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Fermer puis rouvrir le terminal

```bash
uv --version
```

---

## Windows anticiper les problèmes

### La politique bloque le script

La commande utilise une politique temporaire

La politique globale Windows reste inchangée

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### uv est introuvable

Fermer puis rouvrir VS Code

Ou ajouter uv au PATH de la session

```powershell
$env:Path += ";$HOME\.local\bin"
uv --version
```

### Les droits sont refusés

Installer dans le dossier personnel

Ne pas contourner une politique de sécurité

Demander le support informatique si le réseau bloque le téléchargement

---

## Créer le projet test

Dans le terminal

```bash
uv init projet-test
cd projet-test
uv python install 3.13
uv add pandas
```

uv crée `.venv`

uv crée `pyproject.toml`

uv crée `.python-version`

uv crée `uv.lock`

---

Ouvrir le projet dans VS Code

```bash
code .
```

Écrire dans `main.py`

```python
import pandas as pd

ventes = pd.DataFrame({
    "produit": ["stylo", "cahier", "gomme"],
    "quantite": [3, 2, 5],
})

print(ventes)
```

```bash
uv run python main.py
```

---

## Vérifier le poste de travail

Dans VS Code choisir Python Select Interpreter

Vérifier que le chemin contient `.venv`

```bash
uv sync
uv run python main.py
```

`uv sync` recrée les packages décrits dans le verrou

Le projet est prêt

Le code est isolé

Le résultat est reproductible
