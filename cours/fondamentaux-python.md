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

# Les fondamentaux de Python

## Langage Python et modules de la bibliothèque standard

Cours progressif avec travaux pratiques.

---

## Le parcours

| Module | Notions du langage | Bibliothèque standard |
| :--- | :--- | :--- |
| **1. Bases et premier fichier** | Variables, nombres, chaînes (`str`), f-strings | `pathlib` (`Path`, lecture et écriture) |
| **2. Listes, tuples et dossiers** | `list`, `tuple`, déballage, `sorted`, copie | `pathlib` (`iterdir`, `glob`) |
| **3. Ensembles et dictionnaires** | `set` (`\|`, `&`, `-`, `^`), `dict`, `.get()` | — |
| **4. Conditions et contrôles** | Comparaisons, `and` / `or` / `not`, `if` / `elif` / `else`, `is None` | `pathlib` (`exists`, `is_file`, `is_dir`) |
| **5. Boucles et arborescence** | `for`, `while`, `range`, `enumerate`, `break` / `continue` | `pathlib` (`rglob`, `mkdir`), `shutil` |
| **6. Fonctions, erreurs et formats** | `def`, `return`, *docstrings*, `try / except`, `with` | `csv`, `zipfile` |
| **7. Compréhensions et tri avancé** | Compréhensions (`list`, `set`, `dict`), `key=`, `any` / `all` | Combinaison `pathlib`, `csv`, `zipfile` |

---

<!-- _class: split has-doc -->

## Le langage Python et sa bibliothèque standard

<div>

Ce cours aborde à la fois le **langage Python** (variables, types, collections, conditions, boucles, fonctions, exceptions) et quelques **modules de la bibliothèque standard** (`pathlib`, `shutil`, `csv`, `zipfile`).

### Qu'est-ce qu'un module ?
Un **module** est un fichier Python qui regroupe des fonctions, des classes et des outils autour d'un thème précis. On le charge avec `import` :

```python
import csv
from pathlib import Path
```

</div>

<div>

### Pourquoi la bibliothèque standard est-elle utile ?
La **bibliothèque standard** rassemble les modules livrés directement avec Python (principe *« piles incluses »*) :
- **Aucune installation externe** : disponible dès que Python est installé.
- **Fiable et portable** : maintenue officiellement et compatible Windows, macOS et Linux.
- **Productive** : lire un CSV, parcourir des dossiers ou extraire une archive ZIP se fait en quelques lignes, sans tout recoder soi-même.

<div class="note">Chaque notion théorique est accompagnée en bas de diapositive d'un lien vers la <strong>documentation officielle Python</strong>.</div>

</div>

<div class="doc-footer">Documentation officielle Python : <a href="https://docs.python.org/fr/3/tutorial/modules.html">Les modules</a> · <a href="https://docs.python.org/fr/3/library/index.html">La bibliothèque standard Python</a></div>

---

<!-- _class: split compact -->

## Notre mini-univers de cours : L'Atelier du Coin

<div>

Pour comprendre chaque commande Python sur quelques valeurs vérifiables de tête, les diapositives théoriques s'appuient sur un petit atelier de réparation de vélos :

| Produit | Prix HT | Catégorie |
| :--- | ---: | :--- |
| Chambre à air | 9.50 € | Pièce |
| Pneu route | 34.00 € | Pièce |
| Casque urbain | 45.00 € | Accessoire |

</div>

<div>

### Exemples de petits fichiers dans le cours
```text
atelier/
 ├── note_client.txt     → "  Aya | Casque urbain | 2  "
 ├── ventes_lundi.csv    → 3 lignes de ventes
 └── stock.txt           → liste de 4 références
```

<div class="note">Les noms et chiffres de <strong>L'Atelier du Coin</strong> tiennent sur une diapositive : vous pouvez toujours anticiper le résultat avant d'exécuter le code.</div>

</div>

---

<!-- _class: compact -->

## Les données des TP : VéloCité France (T1 2026)

Les travaux pratiques s'appuient sur le dossier `donnees/velocite_france/` d'une entreprise fictive de 5 agences (*Bordeaux, Lille, Lyon, Marseille, Nantes*) spécialisée dans les vélos électriques et accessoires :

| Dossier | Contenu | Usage dans les TP |
| :--- | :--- | :--- |
| `referentiel/` | Catalogue de 12 produits (`catalogue.csv`) et objectifs des 5 agences (`agences.txt`) | Lire des tarifs et objectifs de référence |
| `vrac_depot/` | 14 fichiers en vrac (casse mixte, `.tmp`, fiches texte mal formatées) | Inspecter, nettoyer, contrôler et ranger des fichiers |
| `agences/` | 5 sous-dossiers × 3 mois = 15 CSV de ventes (avec quelques lignes invalides : `N/A`, `??`, `-2`) | Parcourir des sous-dossiers et consolider le CA HT |
| `logistique/` | Listes d'expéditions (avec doublons) et de factures, listes de SKU par agence | Comparer des ensembles et détecter des écarts |
| `logs_bornes/` | 6 fichiers `.log` répartis dans `2026-01/`, `2026-02/`, `2026-03/` | Compter des événements et localiser une panne `CRITICAL` |
| `imports/` | Archive `retours_sav_t1_2026.zip` (manifeste et 3 CSV mensuels) | Extraire une archive ZIP et analyser son contenu |

---

<!-- _class: split compact -->

## Arborescence et méthode de travail

<div>

```text
donnees/velocite_france/
 ├── README_ENTREPRISE.txt
 ├── referentiel/   (catalogue.csv, agences.txt)
 ├── vrac_depot/    (14 fichiers en vrac)
 ├── agences/
 │    ├── bordeaux/ (ventes_2026-01..03.csv)
 │    ├── lille/    (ventes_2026-01..03.csv)
 │    ├── lyon/     (ventes_2026-01..03.csv)
 │    ├── marseille/(ventes_2026-01..03.csv)
 │    └── nantes/   (ventes_2026-01..03.csv)
 ├── logistique/    (expeditions, factures, sku)
 ├── logs_bornes/   (2026-01/, 2026-02/, 2026-03/)
 ├── imports/       (retours_sav_t1_2026.zip)
 └── exports/       (vos fichiers générés !)
```

</div>

<div>

### Comment travailler sereinement
1. Exécutez votre code depuis la **racine du dépôt** (ou via un notebook à la racine) pour que le chemin `Path("donnees/velocite_france")` soit toujours valide.
2. **N'écrasez jamais les sources** : écrivez tous vos résultats dans `exports/`.
3. **Comparez toujours** vos sorties au *Résultat attendu* de la diapositive.

<div class="tip"><strong>Réinitialiser en 1 seconde :</strong> si un dossier est modifié par erreur, lancez dans le terminal :<br><code>python3 donnees/reinitialiser_velocite.py</code></div>

</div>

---

<!-- _class: lead -->

# 1. Variables, texte, calculs et premier fichier

Types de base, chaînes de caractères et découverte de `pathlib`

---

<!-- _class: split cmd -->

## Variables, affectation et types de base

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">variable = valeur</span> <strong>Intention :</strong> donner un nom explicite à une donnée afin de la réutiliser dans un calcul ou un affichage.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>nom_en_snake_case = valeur</code> · <code>type(variable)</code> pour inspecter le type.</div>
</div>

<div>

En Python, une variable associe un **nom** à une valeur grâce à `=`. On choisit des noms en minuscules séparés par `_` (`snake_case`), sans accent ni espace.

```python
article = "Pneu route"   # str  : texte
quantite = 3             # int  : entier
prix_ht = 34.0           # float: décimal (point !)
en_stock = True          # bool : True ou False
remarque = None          # NoneType : absence

print(type(prix_ht))     # <class 'float'>
```

</div>

<div>

### À retenir sur l'affectation
- Python évalue d'abord la **partie droite**, puis l'associe au nom à gauche :
  ```python
  stock = 10
  stock = stock - 2   # vaut désormais 8
  ```
- `=` **affecte** une valeur ; `==` **compare** deux valeurs.
- Un commentaire commence par `#` et est ignoré par Python.

<div class="note">Utilisez un <strong>point</strong> pour les décimales (<code>34.50</code>, jamais <code>34,50</code>) et le tiret bas <code>_</code> pour rendre les grands nombres lisibles (<code>38_000</code>).</div>

</div>

<div class="doc-footer">Documentation officielle Python : <a href="https://docs.python.org/fr/3/tutorial/introduction.html">Introduction informelle à Python</a> · <a href="https://docs.python.org/fr/3/library/functions.html#type">Fonction type()</a></div>

---

<!-- _class: split cmd -->

## Calculer avec des nombres et convertir les types

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">int / float / round</span> <strong>Intention :</strong> effectuer des calculs exacts (totaux, remises, TVA) et convertir du texte en nombre.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>+</code> <code>-</code> <code>*</code> <code>/</code> <code>//</code> <code>%</code> <code>**</code> · <code>int("3")</code> · <code>float("34.5")</code> · <code>round(x, 2)</code></div>
</div>

<div>

```python
quantite = int("3")
prix_ht = float("34.00")
ht_brut = quantite * prix_ht     # 102.0
ht_net = ht_brut * 0.90          # -10% -> 91.8
ttc = round(ht_net * 1.20, 2)    # TVA 20% -> 110.16
print(ttc)
```

| Opérateur | Rôle | Exemple | Résultat |
| :---: | :--- | :--- | :---: |
| `/` | Division décimale | `7 / 2` | `3.5` |
| `//` et `%` | Quotient entier et reste | `7 // 2`, `7 % 2` | `3`, `1` |
| `**` | Puissance | `2 ** 3` | `8` |

</div>

<div>

### Pourquoi convertir explicitement ?

Tout ce qu'on lit dans un fichier texte arrive en Python sous forme de chaîne (`str`). Python **refuse** d'additionner ou de multiplier un texte et un nombre :

```python
"34.0" + 10          # TypeError !
float("34.0") + 10   # 44.0 (OK)
```

<div class="warn"><strong>Attention :</strong> <code>"3" * 2</code> renvoie <code>"33"</code> (répétition de texte) et non <code>6</code> ! Convertissez toujours avec <code>int()</code> ou <code>float()</code> avant de calculer.</div>

</div>

<div class="doc-footer">Documentation officielle Python : <a href="https://docs.python.org/fr/3/library/stdtypes.html#numeric-types-int-float-complex">Types numériques (int, float)</a> · <a href="https://docs.python.org/fr/3/library/functions.html#round">round()</a></div>

---

<!-- _class: split cmd -->

## Nettoyer du texte avec les méthodes de `str`

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">str (méthodes)</span> <strong>Intention :</strong> supprimer les espaces parasites, uniformiser la casse et corriger un texte lu depuis un fichier.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>texte.strip()</code> · <code>.lower()</code> · <code>.upper()</code> · <code>.title()</code> · <code>.replace(ancien, nouveau)</code></div>
</div>

<div>

Dans les fichiers d'entreprise, les saisies manuelles contiennent souvent des espaces en trop ou des majuscules incohérentes.

```python
brut = "  casque URBAIN - 10%  "
propre = brut.strip()
print(propre.lower())            # casque urbain - 10%
print(propre.title())            # Casque Urbain - 10%
print(propre.replace("%", ""))   # casque URBAIN - 10
```

On peut aussi **chaîner** les méthodes :
`brut.strip().lower().replace("%", "")`

</div>

<div>

### Une chaîne est immuable (*immutable*)

Une méthode de `str` ne modifie **jamais** la variable d'origine : elle renvoie une **nouvelle** chaîne.

```python
ville = "  lyon  "
ville.strip()         # résultat perdu !
print(ville)          # "  lyon  "

ville = ville.strip() # résultat conservé
print(ville)          # "lyon"
```

<div class="tip"><strong>Bon réflexe :</strong> dès que vous lisez un texte saisi par un humain, appliquez <code>.strip()</code> puis normalisez la casse (<code>.lower()</code> ou <code>.upper()</code>).</div>

</div>

<div class="doc-footer">Documentation officielle Python : <a href="https://docs.python.org/fr/3/library/stdtypes.html#string-methods">Méthodes des chaînes de caractères (str)</a></div>

---

<!-- _class: split cmd -->

## Découper, trancher et formater du texte

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">split / join / f-string</span> <strong>Intention :</strong> extraire des champs depuis une ligne délimitée et produire un affichage proprement formaté.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>texte.split("|")</code> · <code>"_".join(liste)</code> · <code>texte[debut:fin]</code> · <code>f"{val:.2f}"</code></div>
</div>

<div>

### Découper une ligne et extraire un morceau

```python
ligne = "Aya | Casque urbain | 45.00"
champs = ligne.split("|")
client = champs[0].strip()        # "Aya"
prix = float(champs[2].strip())   # 45.0
```

### Tranches (*slicing*) : fin toujours exclue

```python
code = "FACT_2026-02"
print(code[0:4])   # "FACT" (indices 0, 1, 2, 3)
print(code[5:])    # "2026-02"
print(code[-2:])   # "02" (les 2 derniers)
```

</div>

<div>

### Assembler (`join`) et formater (`f-string`)

```python
morceaux = ["facture", "lyon", "2026-02"]
print("_".join(morceaux))   # facture_lyon_2026-02

total = 110.1
print(f"Total TTC : {total:.2f} EUR")
# Total TTC : 110.10 EUR
```

- `{total:.2f}` force exactement **2 décimales** (indispensable pour des montants en euros).
- `{taux:.1f}%` affiche un pourcentage à 1 décimale.

<div class="note">Les indices commencent toujours à <strong>0</strong>. L'indice <code>-1</code> désigne le dernier caractère.</div>

</div>

<div class="doc-footer">Documentation officielle Python : <a href="https://docs.python.org/fr/3/library/stdtypes.html#str.split">str.split()</a> · <a href="https://docs.python.org/fr/3/tutorial/inputoutput.html">Entrées/sorties et f-strings</a></div>

---

<!-- _class: split cmd -->

## Manipuler un chemin de fichier avec `pathlib.Path`

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">pathlib.Path</span> <strong>Intention :</strong> représenter et inspecter un fichier ou un dossier de manière portable (Windows, macOS, Linux).</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>from pathlib import Path</code> · <code>p = Path("dossier") / "fichier.txt"</code></div>
</div>

<div>

Le module standard `pathlib` remplace avantageusement les chemins écrits en texte brut. L'opérateur `/` assemble proprement dossiers et fichiers :

```python
from pathlib import Path

fichier = Path("atelier") / "note_client.txt"

print(fichier.exists())        # True ou False
print(fichier.name)            # note_client.txt
print(fichier.stem)            # note_client
print(fichier.suffix)          # .txt
print(fichier.parent)          # atelier
print(fichier.stat().st_size)  # taille en octets
```

</div>

<div>

### Anatomie d'un chemin `Path`

| Attribut / Méthode | Valeur sur `atelier/note_client.txt` |
| :--- | :--- |
| `.name` | `"note_client.txt"` (nom complet) |
| `.stem` | `"note_client"` (nom sans extension) |
| `.suffix` | `".txt"` (extension avec le point) |
| `.parent` | `Path("atelier")` (dossier parent) |
| `.exists()` | `True` si présent sur le disque |
| `.stat().st_size` | Taille du fichier en **octets** |

<div class="tip"><strong>Portable partout :</strong> avec <code>Path("a") / "b"</code>, Python choisit automatiquement <code>/</code> (Linux/macOS) ou <code>\</code> (Windows).</div>

</div>

<div class="doc-footer">Documentation officielle Python : <a href="https://docs.python.org/fr/3/library/pathlib.html">Module pathlib — Chemins orientés objet</a></div>

---

<!-- _class: split cmd -->

## Lire et écrire un fichier texte simplement

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">read_text / write_text</span> <strong>Intention :</strong> lire tout le contenu d'un petit fichier texte ou enregistrer un texte propre sur le disque.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>texte = p.read_text(encoding="utf-8")</code> · <code>p.write_text(texte, encoding="utf-8")</code></div>
</div>

<div>

Pour les petits fichiers de configuration, notes ou rapports, `Path` propose deux méthodes directes :

```python
from pathlib import Path

entree = Path("atelier") / "note_client.txt"
contenu = entree.read_text(encoding="utf-8")
print(contenu)

sortie = Path("atelier") / "resume.txt"
sortie.write_text("Client : Aya\nTotal : 90.00 EUR\n",
                  encoding="utf-8")
```

</div>

<div>

### Deux précautions essentielles
1. **Indiquez toujours `encoding="utf-8"`** : cela garantit la bonne lecture des accents (`é`, `è`, `à`) et du symbole `€`, surtout sous Windows.
2. **Attention à `write_text()`** : s'il existe déjà un fichier à ce chemin, son contenu est **remplacé**. Écrivez vos résultats dans un dossier dédié (`exports/`).

<div class="warn">Si le fichier n'existe pas, <code>read_text()</code> lève une erreur <code>FileNotFoundError</code>. Vérifiez d'abord votre chemin avec <code>exists()</code>.</div>

</div>

<div class="doc-footer">Documentation officielle Python : <a href="https://docs.python.org/fr/3/library/pathlib.html#pathlib.Path.read_text">Path.read_text()</a> · <a href="https://docs.python.org/fr/3/library/pathlib.html#pathlib.Path.write_text">Path.write_text()</a></div>

---

<!-- _class: recap -->

## Module 1 : l'essentiel à retenir

1. **Variables et types** : utilisez `snake_case`, vérifiez avec `type()`, et convertissez explicitement le texte lu en `int()` ou `float()` avant tout calcul.
2. **Nettoyage de texte** : les méthodes `str` (`strip`, `lower`, `title`, `replace`, `split`) renvoient une **nouvelle** chaîne sans modifier l'originale.
3. **Formatage** : les *f-strings* (`f"{montant:.2f} EUR"`) affichent proprement les résultats numériques.
4. **Premiers fichiers avec `pathlib.Path`** : construisez les chemins avec `/`, inspectez `.exists()`, `.name`, `.stem`, `.suffix`, `.stat().st_size`, puis lisez/écrivez avec `encoding="utf-8"`.

<div class="doc-footer">Documentation officielle Python : <a href="https://docs.python.org/fr/3/library/stdtypes.html">Types natifs</a> · <a href="https://docs.python.org/fr/3/library/pathlib.html">Module pathlib</a> · <a href="https://docs.python.org/fr/3/tutorial/inputoutput.html">Formatage f-strings</a></div>

---

<!-- _class: practice -->

## TP 1.1 : Inspecter la fiche urgente de Lyon

**Situation :** l'agence de Lyon a déposé en urgence le fichier `NOTE_URGENTE_lyon.txt` dans `donnees/velocite_france/vrac_depot/`. Avant de le traiter, vous devez vérifier sa présence, ses métadonnées et son contenu brut.

Écrivez un script utilisant `pathlib.Path` qui affiche :
1. si le fichier existe (`exists()`) ;
2. son nom complet (`name`), son radical (`stem`) et son extension (`suffix`) ;
3. sa taille en octets (`stat().st_size`) ;
4. son contenu texte brut lu en UTF-8.

**Résultat attendu**

```text
Existe : True
Nom : NOTE_URGENTE_lyon.txt | Radical : NOTE_URGENTE_lyon | Extension : .txt
Taille : 115 octets
Contenu :   client :  Mairie de Villeurbanne | produit : vae urbain city | quantite : 3 | prix_ht : 1450.00 | remise : 10%
```

---

<!-- _class: practice -->

## TP 1.2 : Nettoyer et chiffrer la commande urgente

**Situation :** la fiche `NOTE_URGENTE_lyon.txt` est mal formatée (espaces en trop, casse incohérente, symbole `%` collé à la remise). La direction vous demande le montant net HT et le montant TTC (TVA à 20 %) pour valider le devis.

Sans utiliser de boucle :
1. Lisez le fichier, appliquez `.strip()`, puis découpez sur `"|"` (`split("|")`).
2. Extrayez et nettoyez chaque champ (`client`, `produit` en `.title()`, `quantite` en `int`, `prix_ht` en `float`, `remise_pct` en `float`).
3. Calculez `ht_brut`, `remise_eur`, `ht_net`, `tva_eur` et `ttc`, puis affichez-les avec 2 décimales.

**Résultat attendu**

```text
Client : Mairie de Villeurbanne | Produit : Vae Urbain City (x3)
HT brut : 4350.00 EUR | Remise (10%) : 435.00 EUR
HT net : 3915.00 EUR | TVA (20%) : 783.00 EUR | TTC : 4698.00 EUR
```

---

<!-- _class: practice -->

## TP 1.3 : Normaliser un nom de fichier bancal

**Situation :** la charte comptable de VéloCité France impose le format strict `facture_<agence>_<aaaa-mm>_<numero>.txt` tout en minuscules. Or l'agence de Lille a déposé `vrac_depot/FACT_2026-02_LILLE_021.txt`.

À partir d'un objet `Path` pointant sur ce fichier :
1. Découpez `fichier.stem` sur `"_"` pour récupérer le type, le mois, l'agence et le numéro.
2. Assemblez le nouveau nom normalisé (en remplaçant `FACT` par `facture` et en mettant tout en minuscules, avec `fichier.suffix.lower()`).
3. Affichez l'ancien nom et le nouveau nom (sans renommer le fichier sur le disque pour l'instant).

**Résultat attendu**

```text
Ancien nom  : FACT_2026-02_LILLE_021.txt
Nouveau nom : facture_lille_2026-02_021.txt
```

---

<!-- _class: practice -->

## TP 1.4 : Produire le devis propre dans `exports/`

**Situation :** le service commercial souhaite conserver une trace texte propre de la commande chiffrée au TP 1.2 dans le dossier `donnees/velocite_france/exports/`.

1. Créez le chemin `Path("donnees/velocite_france/exports/devis_villeurbanne.txt")`.
2. Écrivez-y un texte multi-lignes (UTF-8) récapitulant : `Client`, `Produit`, `Quantite`, `Total HT net` et `Total TTC` (formatés à 2 décimales).
3. Relisez le fichier avec `read_text(encoding="utf-8")` et affichez son existence ainsi que son nombre de lignes (`len(texte.splitlines())`).

**Résultat attendu**

```text
Fichier créé : True (5 lignes)
Client : Mairie de Villeurbanne
Produit : Vae Urbain City
Quantite : 3
Total HT net : 3915.00 EUR
Total TTC : 4698.00 EUR
```

---

<!-- _class: lead -->

# 2. Listes, tuples et contenu d'un dossier

Séquences ordonnées, déballage et exploration avec `iterdir()` et `glob()`

---

<!-- _class: split cmd -->

## Créer, indexer et trancher une `list`

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">list</span> <strong>Intention :</strong> regrouper une suite ordonnée et modifiable de valeurs (prix, lignes d'un fichier, chemins de fichiers).</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>liste = [v0, v1, v2]</code> · <code>liste[0]</code> · <code>liste[-1]</code> · <code>liste[1:3]</code></div>
</div>

<div>

Une liste conserve l'**ordre** des éléments, autorise les **doublons** et peut être modifiée à tout moment.

```python
prix = [9.50, 34.00, 45.00, 12.00]

print(prix[0])      # 9.5  (1er élément)
print(prix[-1])     # 12.0 (dernier élément)
print(prix[1:3])    # [34.0, 45.0] (fin exclue)
print(prix[1:])     # [34.0, 45.0, 12.0]

prix[0] = 10.00     # modification en place
```

</div>

<div>

### Tranche `[1:]` : le réflexe pour ignorer un en-tête

Quand on lit un fichier tabulaire, la ligne `0` est souvent l'en-tête (`code;ville;...`). La tranche `lignes[1:]` récupère uniquement les données :

```python
lignes = ["article;prix", "Pneu;34", "Casque;45"]
entete = lignes[0]    # "article;prix"
donnees = lignes[1:]  # ["Pneu;34", "Casque;45"]
```

<div class="warn">Demander un indice qui n'existe pas (ex. <code>prix[10]</code>) déclenche une erreur <code>IndexError</code>.</div>

</div>

<div class="doc-footer">Documentation officielle Python : <a href="https://docs.python.org/fr/3/tutorial/introduction.html">Introduction — Listes</a> · <a href="https://docs.python.org/fr/3/library/stdtypes.html#sequence-types-list-tuple-range">Séquences (list, tuple)</a></div>

---

<!-- _class: split cmd -->

## Modifier, résumer et trier une liste

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">append / sorted / sum</span> <strong>Intention :</strong> enrichir une liste, calculer ses indicateurs (effectif, somme, min, max) et la classer.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>liste.append(x)</code> · <code>len(l)</code> · <code>sum(l)</code> · <code>min(l)</code> · <code>max(l)</code> · <code>sorted(l)</code></div>
</div>

<div>

```python
ventes = [34.0, 9.5, 45.0]
ventes.append(18.5)         # ajoute à la fin
ventes.remove(9.5)          # retire la 1re valeur 9.5

print(len(ventes))          # 3
print(sum(ventes))          # 97.5
print(min(ventes), max(ventes))  # 18.5 45.0

croissant = sorted(ventes)             # nouvelle liste
decroissant = sorted(ventes, reverse=True)
```

</div>

<div>

### `sorted(liste)` vs `liste.sort()`

| Écriture | Effet sur la liste d'origine | Valeur renvoyée |
| :--- | :--- | :--- |
| `sorted(ventes)` | **Intacte** | Nouvelle liste triée |
| `ventes.sort()` | **Modifiée sur place** | `None` |

<div class="warn"><strong>Piège classique :</strong> n'écrivez jamais <code>x = ventes.sort()</code>, car <code>x</code> vaudrait <code>None</code> ! Préférez <code>sorted(ventes)</code> pour garder l'original intact.</div>

</div>

<div class="doc-footer">Documentation officielle Python : <a href="https://docs.python.org/fr/3/tutorial/datastructures.html">Compléments sur les listes</a> · <a href="https://docs.python.org/fr/3/library/functions.html#sorted">sorted()</a></div>

---

<!-- _class: split cmd -->

## Référence ou copie ?

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">list.copy()</span> <strong>Intention :</strong> éviter de modifier accidentellement une liste d'origine lorsque l'on travaille sur une variante.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>copie = originale.copy()</code> ou <code>copie = list(originale)</code></div>
</div>

<div>

Affecter une liste à une autre variable ne crée **pas** de copie : les deux noms désignent la même liste en mémoire.

```python
tarifs = [9.5, 34.0, 45.0]
alias = tarifs
copie = tarifs.copy()

alias.append(60.0)

print(tarifs)   # [9.5, 34.0, 45.0, 60.0] !
print(copie)    # [9.5, 34.0, 45.0] (intacte)
```

</div>

<div>

### Ce qu'il se passe en mémoire

```text
tarifs ──┐
         ├──► [9.5, 34.0, 45.0, 60.0]
alias  ──┘

copie  ─────► [9.5, 34.0, 45.0]
```

<div class="note"><code>copy()</code> réalise une <strong>copie superficielle</strong> : elle suffit pour une liste de nombres ou de chaînes. Pour des structures imbriquées (liste de listes), on utilise <code>copy.deepcopy()</code>.</div>

</div>

<div class="doc-footer">Documentation officielle Python : <a href="https://docs.python.org/fr/3/library/copy.html">Module copy — Copies superficielles et profondes</a></div>

---

<!-- _class: split cmd -->

## Les tuples et le déballage (*unpacking*)

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">tuple</span> <strong>Intention :</strong> regrouper des valeurs fixes (coordonnées, fiche découpée) et les affecter en une seule ligne.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>fiche = ("P01", "Pneu", 34.0)</code> · <code>code, nom, prix = fiche</code></div>
</div>

<div>

Un `tuple` est une séquence ordonnée **non modifiable** (*immutable*). Il protège un regroupement logique contre une modification accidentelle.

```python
fiche = ("P01", "Pneu route", 34.00)
code, nom, prix = fiche      # déballage
print(nom, ":", prix, "EUR") # Pneu route : 34.0 EUR

# Déballer directement un .split() :
ligne = "AG-LYO;Lyon;Sophie Laurent;38000"
code_ag, ville, resp, obj = ligne.split(";")
```

</div>

<div>

### Règles pratiques
- Le déballage fonctionne sur tout tuple ou toute liste : le nombre de variables à gauche doit correspondre au nombre d'éléments à droite (sinon `ValueError`).
- Un tuple à **un seul élément** exige une virgule : `solo = ("Lyon",)`.
- Échanger deux variables sans variable temporaire :
  ```python
  a, b = b, a
  ```

<div class="tip"><strong>Très lisible :</strong> déballer <code>code, ville, resp, obj = ligne.split(";")</code> évite les indices cryptiques <code>cols[0]</code>, <code>cols[1]</code>, <code>cols[2]</code>.</div>

</div>

<div class="doc-footer">Documentation officielle Python : <a href="https://docs.python.org/fr/3/tutorial/datastructures.html">Tuples et séquences</a> · <a href="https://docs.python.org/fr/3/library/stdtypes.html#tuple">Classe tuple</a></div>

---

<!-- _class: split cmd -->

## Lister un dossier et lire les lignes d'un fichier

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">iterdir / glob / splitlines</span> <strong>Intention :</strong> obtenir la liste des fichiers d'un dossier (tous ou selon un motif) et découper un fichier ligne par ligne.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>sorted(dossier.iterdir())</code> · <code>sorted(dossier.glob("*.csv"))</code> · <code>texte.splitlines()</code></div>
</div>

<div>

### Inventorier un dossier avec `pathlib`

```python
from pathlib import Path

dossier = Path("atelier")
tous = sorted(dossier.iterdir())        # tout le contenu
csvs = sorted(dossier.glob("*.csv"))    # motif *.csv

print(len(tous))        # nombre d'entrées
print(tous[0].name)     # premier nom trié
```

### Découper un fichier en liste de lignes

```python
lignes = (dossier / "ventes.csv").read_text(encoding="utf-8").splitlines()
```

</div>

<div>

### Pourquoi `sorted(...)` autour de `iterdir()` et `glob()` ?
- `iterdir()` et `glob()` renvoient un itérateur dont **l'ordre dépend du système d'exploitation**.
- Passer le résultat à `sorted(...)` produit directement une **`list` triée** et reproductible partout !
- `splitlines()` découpe sur les retours à la ligne (`\n` ou `\r\n`) sans laisser de `\n` à la fin de chaque ligne.

<div class="note">En ordre ASCII/Unicode, les <strong>majuscules</strong> (<code>A-Z</code>) passent avant les <strong>minuscules</strong> (<code>a-z</code>) : <code>FACT_...</code> se classe donc avant <code>brouillon_...</code>.</div>

</div>

<div class="doc-footer">Documentation officielle Python : <a href="https://docs.python.org/fr/3/library/pathlib.html#pathlib.Path.iterdir">Path.iterdir()</a> · <a href="https://docs.python.org/fr/3/library/pathlib.html#pathlib.Path.glob">Path.glob()</a> · <a href="https://docs.python.org/fr/3/library/stdtypes.html#str.splitlines">str.splitlines()</a></div>

---

<!-- _class: recap -->

## Module 2 : l'essentiel à retenir

1. **`list`** : séquence ordonnée et modifiable. Utilisez `[0]`, `[-1]`, `[1:]` (pour écarter un en-tête), `len()`, `sum()`, `min()`, `max()`.
2. **Tri et copie** : préférez `sorted(liste)` (qui renvoie une nouvelle liste) à `.sort()`, et utilisez `.copy()` pour éviter les effets de bord par alias.
3. **`tuple` et déballage** : `a, b, c = ligne.split(";")` rend le code clair et immédiatement lisible.
4. **Dossiers et lignes** : `sorted(dossier.iterdir())`, `sorted(dossier.glob("*.ext"))` et `texte.splitlines()` permettent d'explorer de vrais dossiers sans même écrire de boucle.

<div class="doc-footer">Documentation officielle Python : <a href="https://docs.python.org/fr/3/tutorial/datastructures.html">Structures de données</a> · <a href="https://docs.python.org/fr/3/library/pathlib.html">Module pathlib</a></div>

---

<!-- _class: practice -->

## TP 2.1 : Inventorier le dossier `vrac_depot/`

**Situation :** le responsable informatique trouve que `donnees/velocite_france/vrac_depot/` grossit de semaine en semaine et soupçonne la présence de fichiers temporaires oubliés. Il veut un premier état des lieux chiffré.

À l'aide de `Path`, `iterdir()`, `glob()` et `sorted()` :
1. Récupérez la liste triée de tous les fichiers du dossier `vrac_depot/`.
2. Récupérez séparément les fichiers `.tmp` et les fichiers `.txt`.
3. Affichez : le nombre total de fichiers, le nombre de `.txt`, le nombre de `.tmp`, ainsi que le **premier** et le **dernier** nom de fichier dans l'ordre trié.

**Résultat attendu**

```text
Total fichiers : 14 | Fichiers .txt : 9 | Fichiers .tmp : 2
Premier fichier trié : FACT_2026-01_nantes_014.txt
Dernier fichier trié : sauvegarde_caisse.bak
Temporaires trouvés  : ['brouillon_test.tmp', 'export_vieux.tmp']
```

---

<!-- _class: practice -->

## TP 2.2 : Lire et déballer le référentiel des agences

**Situation :** le fichier `donnees/velocite_france/referentiel/agences.txt` répertorie les agences du réseau, leurs responsables et leurs objectifs HT du T1 (séparateur `;`).

1. Lisez le fichier et découpez-le en lignes avec `.splitlines()`.
2. Séparez l'en-tête (`lignes[0]`) des données (`lignes[1:]`) et affichez le nombre d'agences.
3. Déballez la **première** agence et la **dernière** agence en variables `(code, ville, responsable, objectif)` via `.split(";")`, en convertissant l'objectif en `float`.

**Résultat attendu**

```text
En-tête : code;ville;responsable;objectif_t1_ht
Nombre d'agences : 5
Première : AG-BDX | Bordeaux | Claire Moreau | Objectif : 32000.00 EUR
Dernière : AG-NTE | Nantes | Nadia Petit | Objectif : 24000.00 EUR
```

---

<!-- _class: practice -->

## TP 2.3 : Analyser le rapport hebdomadaire de Lyon

**Situation :** le fichier `donnees/velocite_france/vrac_depot/rapport_2026-01_lyon.csv` contient un en-tête suivi de 5 lignes de chiffre d'affaires journalier (du lundi au vendredi).

1. Lisez le fichier avec `.splitlines()` et écartez l'en-tête (`[1:]`).
2. Extrayez les 5 montants dans une liste `montants` de `float` (en accédant aux indices `0` à `4`, sans boucle).
3. Calculez et affichez le total de la semaine (`sum`), la journée minimale (`min`), la journée maximale (`max`), la moyenne (`round(..., 2)`) et la liste triée par ordre croissant sans modifier `montants`.

**Résultat attendu**

```text
Montants : [1450.0, 2890.5, 980.0, 3420.0, 1910.5]
Total semaine : 10651.00 EUR | Moyenne : 2130.20 EUR
Min : 980.00 EUR | Max : 3420.00 EUR
Triés : [980.0, 1450.0, 1910.5, 2890.5, 3420.0]
```

---

<!-- _class: practice -->

## TP 2.4 : Explorer les sous-dossiers d'`agences/`

**Situation :** chaque agence dispose de son propre sous-dossier dans `donnees/velocite_france/agences/` contenant ses exports mensuels de ventes.

1. Listez et triez les sous-dossiers contenus dans `agences/` avec `sorted(...iterdir())`.
2. Affichez les noms des 5 sous-dossiers (ex. via `[d.name ...]` ou en inspectant chaque position `0` à `4`).
3. Dans le sous-dossier `agences/lyon/`, listez les fichiers `*.csv` triés avec `glob("*.csv")`, affichez leur nombre et les noms des **deux premiers** fichiers (`[:2]`).

**Résultat attendu**

```text
Sous-dossiers d'agences (5) : bordeaux, lille, lyon, marseille, nantes
Exports CSV à Lyon : 3
Deux premiers mois : ventes_2026-01.csv, ventes_2026-02.csv
```

---

<!-- _class: lead -->

# 3. Ensembles (`set`) et dictionnaires (`dict`)

Opérations ensemblistes et associations clé → valeur

---

<!-- _class: split cmd -->

## Les ensembles (`set`) : unicité et dédoublonnage

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">set</span> <strong>Intention :</strong> conserver des valeurs uniques (sans doublon) et tester très rapidement la présence d'un élément.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>uniques = set(liste)</code> · <code>s.add(x)</code> · <code>s.discard(x)</code> · <code>x in s</code></div>
</div>

<div>

Un `set` supprime automatiquement tous les doublons. Il n'est pas indexable (`s[0]` provoque une `TypeError`) et son ordre d'affichage n'est pas garanti.

```python
commandes = ["C01", "C02", "C01", "C03", "C02"]
uniques = set(commandes)

print(len(commandes))        # 5 lignes au total
print(len(uniques))          # 3 commandes uniques
print(len(commandes) - len(uniques))  # 2 doublons !
print("C02" in uniques)      # True
```

</div>

<div>

### Piège classique : l'ensemble vide

```python
d = {}       # C'est un dictionnaire vide (dict) !
s = set()    # C'est un ensemble vide (set) !
```

### Afficher proprement un ensemble

Puisqu'un `set` n'a pas d'ordre garanti, utilisez `sorted(mon_set)` pour afficher ses éléments de façon toujours reproductible (ce qui renvoie une `list`).

<div class="tip"><strong>Super-pouvoir pratique :</strong> comparer <code>len(lignes)</code> et <code>len(set(lignes))</code> détecte instantanément la présence de doublons dans un fichier !</div>

</div>

<div class="doc-footer">Documentation officielle Python : <a href="https://docs.python.org/fr/3/tutorial/datastructures.html">Ensembles (sets)</a> · <a href="https://docs.python.org/fr/3/library/stdtypes.html#set-types-set-frozenset">Type set</a></div>

---

<!-- _class: split cmd -->

## Croiser deux ensembles (`|`, `&`, `-`, `^`)

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">|  &  -  ^</span> <strong>Intention :</strong> comparer deux listes de références ou deux fichiers en une seule opération mathématique.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>a | b</code> (union) · <code>a &amp; b</code> (intersection) · <code>a - b</code> (différence) · <code>a ^ b</code> (exclusifs)</div>
</div>

<div>

```python
expedies = {"C01", "C02", "C03"}
factures = {"C02", "C03", "C04"}

print(expedies & factures)  # {'C02', 'C03'} communs
print(expedies - factures)  # {'C01'} expédié non facturé !
print(factures - expedies)  # {'C04'} facturé non expédié !
print(expedies | factures)  # {'C01', 'C02', 'C03', 'C04'}
print(expedies ^ factures)  # {'C01', 'C04'} écarts totaux
```

</div>

<div>

### Guide de lecture métier

| Opération | Question concrète à laquelle elle répond |
| :---: | :--- |
| `a \| b` | Tout ce qui apparaît dans `a` **ou** `b` |
| `a & b` | Ce qui est présent dans `a` **et** `b` (conformes) |
| `a - b` | Dans `a`, mais **absent** de `b` (oublis côté `b`) |
| `a ^ b` | Présent dans un seul des deux (tous les écarts) |
| `a <= b` | Tous les éléments de `a` sont-ils inclus dans `b` ? |

<div class="note">La différence n'est pas symétrique : <code>expedies - factures</code> et <code>factures - expedies</code> répondent à deux problèmes métier différents.</div>

</div>

<div class="doc-footer">Documentation officielle Python : <a href="https://docs.python.org/fr/3/library/stdtypes.html#set-types-set-frozenset">Opérations ensemblistes sur set</a></div>

---

<!-- _class: split cmd -->

## Les dictionnaires (`dict`) : associer clé et valeur

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">dict / .get()</span> <strong>Intention :</strong> stocker une fiche structurée ou une table de correspondance (ex. code produit → prix).</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>d = {"cle": valeur}</code> · <code>d["cle"]</code> · <code>d.get("cle", defaut)</code></div>
</div>

<div>

Un dictionnaire associe des **clés uniques** à des valeurs de n'importe quel type.

```python
produit = {
    "sku": "PNEU-01",
    "nom": "Pneu route",
    "prix_ht": 34.00,
}

print(produit["nom"])                 # Pneu route
produit["prix_ht"] = 36.00            # modification
produit["stock"] = 12                 # ajout d'une clé
print("tva" in produit)               # False
print(produit.get("tva", 20))         # 20 (valeur par défaut)
```

</div>

<div>

### `d["cle"]` vs `d.get("cle", defaut)`

| Écriture | Si la clé existe | Si la clé manque |
| :--- | :--- | :--- |
| `produit["tva"]` | Renvoie la valeur | Lève une **`KeyError`** |
| `produit.get("tva")` | Renvoie la valeur | Renvoie `None` |
| `produit.get("tva", 20)` | Renvoie la valeur | Renvoie `20` |

<div class="tip"><strong>Bon réflexe :</strong> testez la présence d'une clé avec <code>cle in dico</code> (très rapide), ou utilisez <code>.get()</code> dès qu'une information peut manquer.</div>

</div>

<div class="doc-footer">Documentation officielle Python : <a href="https://docs.python.org/fr/3/tutorial/datastructures.html">Dictionnaires</a> · <a href="https://docs.python.org/fr/3/library/stdtypes.html#dict.get">dict.get()</a></div>

---

<!-- _class: split cmd -->

## Dictionnaires imbriqués et vues (`.keys()`, `.values()`, `.items()`)

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">dict imbriqué</span> <strong>Intention :</strong> représenter tout un référentiel (ex. un catalogue indexé par SKU) et accéder directement à un attribut.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>catalogue["P01"]["prix_ht"]</code> · <code>d.keys()</code> · <code>d.values()</code> · <code>d.items()</code></div>
</div>

<div>

Un dictionnaire peut contenir d'autres dictionnaires ou des listes : c'est la structure idéale pour un catalogue ou un bilan par agence.

```python
catalogue = {
    "P01": {"nom": "Pneu route", "prix_ht": 34.0},
    "C01": {"nom": "Casque urbain", "prix_ht": 45.0},
}

print(catalogue["P01"]["nom"])         # Pneu route
catalogue["P01"]["prix_ht"] = 35.70    # mise à jour
print(list(catalogue.keys()))          # ['P01', 'C01']
```

</div>

<div>

### Les trois vues d'un dictionnaire

| Méthode | Contenu renvoyé |
| :--- | :--- |
| `d.keys()` | Les clés (`"P01"`, `"C01"`) |
| `d.values()` | Les valeurs (les sous-dictionnaires) |
| `d.items()` | Les couples `(cle, valeur)` |

<div class="note">Depuis Python 3.7, les dictionnaires conservent l'<strong>ordre d'insertion</strong> des clés. Utilisez <code>d.pop("cle")</code> pour retirer une entrée en récupérant sa valeur.</div>

</div>

<div class="doc-footer">Documentation officielle Python : <a href="https://docs.python.org/fr/3/library/stdtypes.html#mapping-types-dict">Types de correspondance (dict) et vues</a></div>

---

<!-- _class: has-doc compact -->

## Choisir la bonne collection selon le problème

| Type | Syntaxe | Ordonné | Modifiable | Doublons | Usage privilégié en entreprise |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `list` | `[a, b]` | Oui | Oui | Oui | Série chronologique, lignes d'un fichier, liste de chemins |
| `tuple` | `(a, b)` | Oui | Non | Oui | Enregistrement fixe, coordonnées, retour multiple |
| `set` | `{a, b}` | Non | Oui | **Non** | Dédoublonnage, comparaison de deux exports (`&`, `-`, `\|`) |
| `dict` | `{"k": v}` | Insertion | Oui | Clés uniques | Fiche nommée, table tarifaire par SKU, totaux par agence |

<div class="tip"><strong>Question guide :</strong> si vous cherchez une valeur par son <em>numéro de position</em> → <code>list</code> ou <code>tuple</code>. Si vous voulez <em>comparer deux ensembles sans doublons</em> → <code>set</code>. Si vous cherchez une valeur par un <em>code ou un nom</em> → <code>dict</code>.</div>

<div class="doc-footer">Documentation officielle Python : <a href="https://docs.python.org/fr/3/tutorial/datastructures.html">Structures de données Python</a></div>

---

<!-- _class: recap -->

## Module 3 : l'essentiel à retenir

1. **`set`** élimine automatiquement les doublons et compare deux fichiers en une ligne grâce à `|` (union), `&` (communs), `-` (manquants) et `^` (écarts).
2. **`set()`** crée un ensemble vide (alors que `{}` crée un dictionnaire vide). Utilisez `sorted(mon_set)` pour un affichage reproductible.
3. **`dict`** associe des clés uniques à des valeurs ; utilisez `cle in d` et `d.get(cle, defaut)` pour éviter les `KeyError`.
4. **Imbrication** : `{sku: {"nom": ..., "prix_ht": ...}}` modélise naturellement un catalogue ou un référentiel d'entreprise.

<div class="doc-footer">Documentation officielle Python : <a href="https://docs.python.org/fr/3/library/stdtypes.html#set-types-set-frozenset">Type set</a> · <a href="https://docs.python.org/fr/3/library/stdtypes.html#mapping-types-dict">Type dict</a></div>

---

<!-- _class: practice -->

## TP 3.1 : Détecter les colis expédiés mais jamais facturés

**Situation :** la direction financière soupçonne des pertes de chiffre d'affaires. L'entrepôt tient la liste des commandes expédiées dans `logistique/expeditions_t1.txt`, tandis que la comptabilité tient `logistique/factures_t1.txt`.

En utilisant `.splitlines()` et `set(...)` :
1. Comparez le nombre de lignes et le nombre de commandes uniques dans `expeditions_t1.txt` pour trouver combien de **doublons** ont été saisis par erreur.
2. Comptez les commandes conformes (expédiées **et** facturées).
3. Affichez les listes triées des commandes **expédiées mais non facturées**, puis **facturées mais non expédiées**.

**Résultat attendu**

```text
Expéditions : 26 lignes -> 23 uniques (3 doublons)
Commandes conformes : 19
Expédiées non facturées (4) : ['CMD-2026-007', 'CMD-2026-014', 'CMD-2026-021', 'CMD-2026-023']
Facturées non expédiées (3) : ['CMD-2026-024', 'CMD-2026-025', 'CMD-2026-026']
```

---

<!-- _class: practice -->

## TP 3.2 : Comparer les produits vendus à Lyon et Bordeaux

**Situation :** la direction commerciale souhaite comparer le mix produit vendu au T1 par l'agence de Lyon (`logistique/sku_lyon.txt`) et celle de Bordeaux (`logistique/sku_bordeaux.txt`).

Chargez chaque fichier dans un `set`, puis affichez :
1. le nombre total de SKU distincts vendus sur les deux agences réunies (`|`) ;
2. le nombre de SKU vendus **en commun** par les deux agences (`&`) ;
3. les SKU vendus **uniquement à Lyon** (`-`) et **uniquement à Bordeaux** (`-`) ;
4. l'ensemble trié des SKU exclusifs à l'une ou l'autre agence (`^`).

**Résultat attendu**

```text
Catalogue cumulé : 11 SKU | Communs : 8 SKU
Uniquement Lyon     : ['ACC-ANT-02']
Uniquement Bordeaux : ['ACC-SAC-03', 'BAT-CHG-02']
Différence symétrique : ['ACC-ANT-02', 'ACC-SAC-03', 'BAT-CHG-02']
```

---

<!-- _class: practice -->

## TP 3.3 : Construire la fiche dictionnaire de l'agence de Lyon

**Situation :** vous préparez l'annuaire interne des agences à partir de `donnees/velocite_france/referentiel/agences.txt`.

1. Lisez le fichier, retirez l'en-tête et sélectionnez la ligne de Lyon (indice `2`).
2. Déballez ses 4 colonnes et construisez un dictionnaire `agence_lyon` avec les clés `"code"`, `"ville"`, `"responsable"` et `"objectif_t1_ht"` (en `float`).
3. Ajoutez la clé `"effectif": 8`.
4. Affichez le dictionnaire, puis lisez la clé `"telephone"` avec `.get("telephone", "Non renseigne")` sans provoquer d'erreur.

**Résultat attendu**

```text
{'code': 'AG-LYO', 'ville': 'Lyon', 'responsable': 'Sophie Laurent', 'objectif_t1_ht': 38000.0, 'effectif': 8}
Téléphone : Non renseigne
```

---

<!-- _class: practice -->

## TP 3.4 : Créer un mini-annuaire tarifaire imbriqué

**Situation :** les prix des 4 modèles de VAE (les 4 premières lignes produits de `referentiel/catalogue.csv`) doivent être chargés dans un dictionnaire indexé par SKU pour appliquer une hausse fournisseur de +5 % sur le `VAE-URB-01`.

1. Lisez `referentiel/catalogue.csv` avec `.splitlines()` et prenez la tranche `[1:5]`.
2. Construisez un dictionnaire imbriqué `tarifs` associant chaque `sku` à `{"nom": ..., "prix_ht": float(...)}`.
3. Appliquez +5 % (`round(... * 1.05, 2)`) au prix du `"VAE-URB-01"`.
4. Affichez son nouveau prix et vérifiez si le code inconnu `"VAE-XXX-99"` appartient à `tarifs`.

**Résultat attendu**

```text
Nb de VAE chargés : 4
VAE-URB-01 (VAE Urbain City 28) : 1522.50 EUR HT
Code VAE-XXX-99 présent : False
```

---

<!-- _class: lead -->

# 4. Conditions et contrôle qualité

Logique booléenne, branchements `if / elif / else` et clauses de garde

---

<!-- _class: split cmd -->

## Comparaisons et opérateurs logiques (`and`, `or`, `not`)

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">== != &lt; &gt; / and or not</span> <strong>Intention :</strong> évaluer une règle métier et produire un booléen (<code>True</code> ou <code>False</code>).</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>cond1 and cond2</code> · <code>cond1 or cond2</code> · <code>not cond</code> · <code>10 &lt;= x &lt;= 20</code></div>
</div>

<div>

| Opérateur | Sens | Exemple | Résultat |
| :---: | :--- | :--- | :---: |
| `==` / `!=` | Égal / différent | `5 != 3` | `True` |
| `<` `<=` `>` `>=` | Ordre | `10 <= 15 < 20` | `True` |
| `in` / `not in` | Appartenance | `"py" in "python"` | `True` |
| `and` | **Les deux** vraies | `True and False` | `False` |
| `or` | **Au moins une** vraie | `True or False` | `True` |
| `not` | Inverse le booléen | `not False` | `True` |

</div>

<div>

### Enchaînement de comparaisons

En Python, on peut écrire naturellement un encadrement comme en mathématiques :

```python
taux = 87.8
print(80 <= taux < 100)   # True
```

<div class="warn"><strong>Attention :</strong> comme en SQL, <code>and</code> est prioritaire sur <code>or</code> ! Voyons sur la diapositive suivante pourquoi des parenthèses manquantes peuvent fausser une règle commerciale.</div>

</div>

<div class="doc-footer">Documentation officielle Python : <a href="https://docs.python.org/fr/3/library/stdtypes.html#comparisons">Comparaisons</a> · <a href="https://docs.python.org/fr/3/library/stdtypes.html#boolean-operations-and-or-not">Opérations booléennes (and, or, not)</a></div>

---

<!-- _class: has-doc compact -->

## Démonstration : pourquoi `and` passe avant `or`

Règle commerciale de l'Atelier : **remise accordée** si `(client_fidele ou parrainage)` **ET** `montant >= 50`.
En Python, `and` a une priorité plus forte que `or` (comme `×` sur `+`). Sans parenthèses, `client_fidele or parrainage and montant >= 50` est lu comme `client_fidele or (parrainage and montant >= 50)`.

| Commande (`fidele`, `parrainage`, `montant`) | Sans parenthèses : `fidele` **or** (`parrainage` and `>= 50`) | Avec parenthèses : (`fidele` or `parrainage`) **and** `>= 50` |
| :--- | :--- | :--- |
| Fidèle, sans parrain, **20 €** | **`True or False` → `True` (remise donnée à tort !)** | **`True and False` → `False` (refusé)** |
| Fidèle, sans parrain, 80 € | `True or False` → `True` | `True and True` → `True` |
| Nouveau, parrainé, 80 € | `False or True` → `True` | `True and True` → `True` |
| Nouveau, parrainé, 20 € | `False or False` → `False` | `True and False` → `False` |

<div class="tip"><strong>Règle d'or :</strong> dès qu'une condition combine <code>and</code> et <code>or</code>, ajoutez toujours des parenthèses explicites pour supprimer toute ambiguïté.</div>

<div class="doc-footer">Documentation officielle Python : <a href="https://docs.python.org/fr/3/reference/expressions.html#operator-precedence">Priorité des opérateurs</a></div>

---

<!-- _class: split cmd -->

## Prendre une décision avec `if / elif / else`

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">if / elif / else</span> <strong>Intention :</strong> exécuter un bloc d'instructions différent selon le premier cas vérifié.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>if cond1:</code> … <code>elif cond2:</code> … <code>else:</code> (blocs indentés de 4 espaces)</div>
</div>

<div>

```python
taux = 87.8

if taux >= 100:
    statut = "OBJECTIF DEPASSE"
elif taux >= 80:
    statut = "EN BONNE VOIE"
elif taux >= 60:
    statut = "SOUS SURVEILLANCE"
else:
    statut = "ALERTE"

print(statut)   # EN BONNE VOIE
```

</div>

<div>

### Deux points clés à retenir
1. **Un seul bloc s'exécute** : dès qu'une condition est vraie, Python ignore tous les `elif` et le `else` qui suivent. L'**ordre des tests** est donc crucial (du seuil le plus élevé au plus bas, ou inversement).
2. **L'indentation délimite les blocs** : après chaque `:`, décalez toujours de **4 espaces**. Un mauvais alignement provoque une `IndentationError`.

<div class="note">Si vous mettez deux <code>if</code> indépendants l'un après l'autre au lieu de <code>if / elif</code>, les deux blocs peuvent s'exécuter successivement.</div>

</div>

<div class="doc-footer">Documentation officielle Python : <a href="https://docs.python.org/fr/3/tutorial/controlflow.html">L'instruction if</a> · <a href="https://docs.python.org/fr/3/reference/compound_stmts.html#the-if-statement">Référence — if</a></div>

---

<!-- _class: split cmd -->

## Valeurs fausses (*falsy*), `is None` et clauses de garde

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">is None / guard clause</span> <strong>Intention :</strong> écarter d'entrée les cas invalides ou vides avant d'exécuter le calcul principal.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>if not liste:</code> · <code>if x is None:</code> · <code>if denom &lt;= 0:</code></div>
</div>

<div>

### Valeurs considérées comme fausses en condition
`False`, `None`, `0`, `0.0`, `""`, `[]`, `()`, `{}`, `set()`. Toutes les autres valeurs sont vraies (*truthy*).

```python
objectif = 0
ca = 5000

# Clause de garde : on écarte le cas invalide en premier
if objectif <= 0:
    print("OBJECTIF INVALIDE")
else:
    taux = ca / objectif * 100
    print(f"Taux : {taux:.1f}%")
```

</div>

<div>

### Tester l'absence de valeur : `is None`

Pour distinguer une valeur absente (`None`) de `0` ou `""`, écrivez toujours `is None` ou `is not None` :

```python
remise = None
if remise is None:
    print("Aucune remise définie")
```

<div class="tip"><strong>Pourquoi une clause de garde ?</strong> Traiter le cas d'erreur dès les premières lignes évite une division par zéro (<code>ZeroDivisionError</code>) et limite l'imbrication des <code>if</code>.</div>

</div>

<div class="doc-footer">Documentation officielle Python : <a href="https://docs.python.org/fr/3/library/stdtypes.html#truth-value-testing">Évaluation de la valeur de vérité</a></div>

---

<!-- _class: split cmd -->

## Contrôler un fichier avant de le traiter

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">exists / is_file / startswith</span> <strong>Intention :</strong> sécuriser un script qui manipule des fichiers ou décide du dossier de destination.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>p.exists()</code> · <code>p.is_file()</code> · <code>p.is_dir()</code> · <code>p.name.lower().startswith("fact")</code></div>
</div>

<div>

```python
from pathlib import Path

p = Path("atelier/note_client.txt")

if not p.exists():
    etat = "INTROUVABLE"
elif not p.is_file():
    etat = "DOSSIER"
elif p.suffix.lower() == ".tmp":
    etat = "TEMPORAIRE"
elif p.stat().st_size == 0:
    etat = "VIDE"
else:
    etat = "PRET"
```

</div>

<div>

### Tester le nom ou l'extension d'un fichier
- `p.suffix.lower()` renvoie toujours l'extension normalisée (`".csv"`, `".txt"`, `".tmp"`).
- `p.name.lower().startswith("fact")` repère aussi bien `FACT_01.txt` que `fact_02.txt`.
- `p.is_dir()` permet de distinguer un sous-dossier d'un fichier ordinaire (`p.is_file()`).

<div class="tip"><strong>Réflexe d'automatisation :</strong> un bon script ne suppose jamais qu'un dossier ne contient que des fichiers propres — il contrôle toujours avant de lire.</div>

</div>

<div class="doc-footer">Documentation officielle Python : <a href="https://docs.python.org/fr/3/library/pathlib.html#pathlib.Path.is_file">Path.is_file() / is_dir()</a> · <a href="https://docs.python.org/fr/3/library/stdtypes.html#str.startswith">str.startswith()</a></div>

---

<!-- _class: recap -->

## Module 4 : l'essentiel à retenir

1. **Priorité logique** : `and` passe avant `or` ; mettez toujours des parenthèses lorsque vous les combinez.
2. **`if / elif / else`** : un seul bloc est exécuté, dans l'ordre des conditions. Indentez strictement par blocs de 4 espaces.
3. **Clauses de garde et `is None`** : écartez en premier les cas invalides (`objectif <= 0`, `not p.exists()`, `val is None`) avant le calcul principal.
4. **Contrôle de fichiers** : vérifiez `exists()`, `is_file()`, `suffix.lower()`, `stat().st_size` et `startswith()` avant de manipuler un fichier inconnu.

<div class="doc-footer">Documentation officielle Python : <a href="https://docs.python.org/fr/3/tutorial/controlflow.html">Contrôle de flux</a> · <a href="https://docs.python.org/fr/3/library/stdtypes.html#truth-value-testing">Valeurs de vérité</a></div>

---

<!-- _class: practice -->

## TP 4.1 : Contrôler un fichier avant traitement

**Situation :** votre script de comptabilité doit vérifier la validité d'un fichier déposé dans `donnees/velocite_france/vrac_depot/` avant de l'ouvrir.

Écrivez un bloc `if / elif / else` qui classe un chemin `p` en :
- `"INTROUVABLE"` si le chemin n'existe pas ;
- `"TEMPORAIRE_A_IGNORER"` si son extension vaut `.tmp` ;
- `"FICHIER_VIDE"` si sa taille vaut `0` octet ;
- `"VALIDE (<taille> octets)"` sinon.

Testez votre code successivement sur 3 fichiers de `vrac_depot/` : `FACT_2026-01_nantes_014.txt`, `brouillon_test.tmp` et `FACT_2026-04_paris_099.txt`.

**Résultat attendu**

```text
FACT_2026-01_nantes_014.txt -> VALIDE (114 octets)
brouillon_test.tmp          -> TEMPORAIRE_A_IGNORER
FACT_2026-04_paris_099.txt  -> INTROUVABLE
```

---

<!-- _class: practice -->

## TP 4.2 : Classer le niveau d'alerte d'une agence

**Situation :** la direction classe chaque agence selon son taux d'atteinte (`ca / objectif * 100`) :
- si `objectif <= 0` → `"OBJECTIF INVALIDE"` (clause de garde obligatoire !) ;
- `>= 100 %` → `"OBJECTIF DEPASSE"` ; `>= 80 %` → `"EN BONNE VOIE"` ; `>= 60 %` → `"SOUS SURVEILLANCE"` ; sinon `"ALERTE"`.

Testez votre règle sur les 4 cas ci-dessous (les objectifs réels viennent de `referentiel/agences.txt`) :

**Résultat attendu**

| Agence | Objectif HT | CA HT | Statut attendu |
| :--- | ---: | ---: | :--- |
| Lyon | 38 000.00 | 43 754.00 | `OBJECTIF DEPASSE (115.1%)` |
| Bordeaux | 32 000.00 | 28 090.00 | `EN BONNE VOIE (87.8%)` |
| Marseille | 29 000.00 | 18 230.00 | `SOUS SURVEILLANCE (62.9%)` |
| Test | 0.00 | 5 000.00 | `OBJECTIF INVALIDE` |

---

<!-- _class: practice -->

## TP 4.3 : Arbitrer la règle de livraison gratuite

**Situation :** VéloCité France offre la livraison gratuite si :
- la commande est passée par un **client pro ET son montant HT >= 500 €**, **OU**
- le **montant HT >= 1 500 € ET la livraison n'est pas en Corse**.

Traduisez cette règle en une expression booléenne `livraison_gratuite` correctement parenthésée et vérifiez les 4 profils ci-dessous.

**Résultat attendu**

| Profil testé | `client_pro` | `montant_ht` | `zone_corse` | `livraison_gratuite` |
| :--- | :---: | ---: | :---: | :---: |
| Pro 600 € Corse | `True` | 600 | `True` | `True` |
| Particulier 1 600 € Lyon | `False` | 1600 | `False` | `True` |
| Particulier 1 600 € Corse | `False` | 1600 | `True` | `False` |
| Pro 300 € Lyon | `True` | 300 | `False` | `False` |

---

<!-- _class: practice -->

## TP 4.4 : Décider du dossier cible dans `vrac_depot/`

**Situation :** avant d'automatiser le rangement complet au Module 5, vous mettez au point la règle de routage d'un fichier `p` de `vrac_depot/` selon `p.name.lower()` et `p.suffix.lower()` :
- extension `.tmp` → `"A_SUPPRIMER"` ;
- nom commençant par `"fact"` → `"factures"` ;
- nom commençant par `"devis"` → `"devis"` ;
- extension `.csv` → `"rapports"` ;
- tout le reste → `"autres"`.

**Résultat attendu**

| Fichier testé | Dossier cible |
| :--- | :--- |
| `FACT_2026-02_LILLE_021.txt` | `factures` |
| `devis_2026-01_LYON_001.txt` | `devis` |
| `rapport_2026-01_lyon.csv` | `rapports` |
| `brouillon_test.tmp` | `A_SUPPRIMER` |
| `sauvegarde_caisse.bak` | `autres` |

---

<!-- _class: lead -->

# 5. Boucles et parcours de sous-dossiers

Itération avec `for` et `while`, parcours `rglob()` et copie de fichiers

---

<!-- _class: split cmd -->

## Parcourir une collection ou un fichier avec `for`

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">for x in iterable</span> <strong>Intention :</strong> exécuter le même traitement sur chaque élément d'une liste, d'un dossier ou d'un fichier.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>for element in collection:</code> (bloc indenté)</div>
</div>

<div>

```python
prix = [9.50, 34.00, 45.00]
for p in prix:
    print(f"TTC : {p * 1.20:.2f} EUR")
```

### Parcourir les clés et valeurs d'un dictionnaire

```python
stock = {"Pneu": 12, "Casque": 4}
for article, qte in stock.items():
    print(f"{article} : {qte} unités")
```

</div>

<div>

### Parcourir directement les lignes d'un fichier

```python
from pathlib import Path

lignes = Path("atelier/stock.txt").read_text(encoding="utf-8").splitlines()
for ligne in lignes:
    print(ligne.strip())
```

<div class="tip"><strong>Nommage clair :</strong> donnez à la variable de boucle un nom au singulier (<code>for fichier in fichiers:</code>, <code>for ligne in lignes:</code>) pour lire le code comme une phrase.</div>

</div>

<div class="doc-footer">Documentation officielle Python : <a href="https://docs.python.org/fr/3/tutorial/controlflow.html">L'instruction for</a> · <a href="https://docs.python.org/fr/3/reference/compound_stmts.html#the-for-statement">Référence — for</a></div>

---

<!-- _class: split cmd -->

## Compter et numéroter : `range()` et `enumerate()`

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">range / enumerate</span> <strong>Intention :</strong> répéter un nombre exact de fois ou connaître le numéro de ligne pendant un parcours.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>range(debut, fin, pas)</code> · <code>for num, ligne in enumerate(lignes, start=1):</code></div>
</div>

<div>

### Générer une suite de nombres : `range()`
La borne de fin est toujours **exclue** :
- `range(4)` → `0, 1, 2, 3`
- `range(1, 5)` → `1, 2, 3, 4`
- `range(0, 10, 2)` → `0, 2, 4, 6, 8`

```python
for mois in range(1, 4):
    print(f"ventes_2026-0{mois}.csv")
```

</div>

<div>

### Numéroter des lignes : `enumerate()`

Très utile pour indiquer le numéro exact d'une ligne d'erreur dans un fichier `.log` ou `.csv` :

```python
lignes = ["INFO OK", "ERROR Panne", "INFO Fin"]
for num, ligne in enumerate(lignes, start=1):
    if "ERROR" in ligne:
        print(f"Ligne {num} : {ligne}")
# Ligne 2 : ERROR Panne
```

<div class="tip">Avec <code>start=1</code>, le numéro correspond exactement au numéro de ligne affiché dans VS Code.</div>

</div>

<div class="doc-footer">Documentation officielle Python : <a href="https://docs.python.org/fr/3/library/functions.html#func-range">range()</a> · <a href="https://docs.python.org/fr/3/library/functions.html#enumerate">enumerate()</a></div>

---

<!-- _class: split cmd -->

## Accumuler des totaux et compter par catégorie

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">accumulateur / dict</span> <strong>Intention :</strong> additionner des montants ou compter des occurrences par clé (agence, niveau de log, produit).</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>compteur[cle] = compteur.get(cle, 0) + 1</code></div>
</div>

<div>

### Accumuler une somme
```python
montants = [34.0, 45.0, 9.5]
total = 0.0                # 1. Initialiser AVANT la boucle
for m in montants:
    total += m             # 2. Ajouter à chaque tour
print(total)               # 88.5
```

### Compter par catégorie dans un dictionnaire
```python
niveaux = ["INFO", "ERROR", "INFO", "WARNING", "ERROR"]
compteur = {}
for niv in niveaux:
    compteur[niv] = compteur.get(niv, 0) + 1
print(compteur)   # {'INFO': 2, 'ERROR': 2, 'WARNING': 1}
```

</div>

<div>

### Comment fonctionne `compteur.get(niv, 0) + 1` ?
- **1re fois** que `"ERROR"` apparaît : `.get("ERROR", 0)` renvoie `0`, puis `+ 1` enregistre `1`.
- **2e fois** : `.get("ERROR", 0)` renvoie `1`, puis `+ 1` enregistre `2`.

Ce schéma fonctionne aussi pour **sommer des montants par agence** :
```python
ca_agence[ville] = ca_agence.get(ville, 0.0) + montant
```

<div class="warn"><strong>Erreur fréquente :</strong> réinitialiser <code>total = 0</code> <em>à l'intérieur</em> de la boucle efface l'accumulation à chaque tour !</div>

</div>

<div class="doc-footer">Documentation officielle Python : <a href="https://docs.python.org/fr/3/library/stdtypes.html#dict.get">dict.get()</a> · <a href="https://docs.python.org/fr/3/tutorial/datastructures.html">Parcourir des dictionnaires</a></div>

---

<!-- _class: split cmd -->

## Boucle `while` et contrôle de flux (`break` / `continue`)

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">while / break / continue</span> <strong>Intention :</strong> répéter tant qu'une condition reste vraie, sauter une ligne inutile ou stopper dès qu'un événement est trouvé.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>while cond:</code> · <code>continue</code> (tour suivant) · <code>break</code> (quitter la boucle)</div>
</div>

<div>

### `while` : tant qu'une condition est vraie

```python
stock = 3
while stock > 0:
    print(f"Vente ! Reste {stock - 1}")
    stock -= 1   # indispensable pour s'arrêter !
```

### `continue` et `break` dans un `for`

```python
lignes = ["INFO OK", "WARNING Lent", "CRITICAL Panne", "ERROR Fin"]
for ligne in lignes:
    if ligne.startswith("INFO"):
        continue         # ignore les lignes INFO
    if "CRITICAL" in ligne:
        print("Alerte :", ligne)
        break            # stoppe dès la 1re panne critique
```

</div>

<div>

### Quand utiliser `continue` ou `break` ?
- **`continue`** saute immédiatement le reste du tour en cours pour passer à l'élément suivant (idéal pour ignorer les fichiers `.tmp` ou les lignes `INFO`).
- **`break`** sort immédiatement de la boucle qui le contient (idéal dès qu'on a trouvé la première anomalie critique).

<div class="warn"><strong>Boucle imbriquée :</strong> un <code>break</code> ne sort que de la boucle la plus interne. Pour sortir de deux boucles imbriquées, testez un drapeau (ex. <code>if trouve: break</code>).</div>

</div>

<div class="doc-footer">Documentation officielle Python : <a href="https://docs.python.org/fr/3/reference/compound_stmts.html#the-while-statement">Instruction while</a> · <a href="https://docs.python.org/fr/3/tutorial/controlflow.html">break et continue</a></div>

---

<!-- _class: split cmd -->

## Parcourir des sous-dossiers (`rglob`) et ranger des fichiers

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">rglob / mkdir / shutil.copy2</span> <strong>Intention :</strong> explorer récursivement tous les sous-dossiers, créer une arborescence cible et copier/renommer des fichiers.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>sorted(racine.rglob("*.csv"))</code> · <code>d.mkdir(parents=True, exist_ok=True)</code> · <code>shutil.copy2(src, dst)</code></div>
</div>

<div>

```python
from pathlib import Path
import shutil

# Parcourt tous les sous-dossiers automatiquement
for fichier in sorted(Path("agences").rglob("*.csv")):
    agence = fichier.parent.name
    print(agence, "->", fichier.name)

# Créer un sous-dossier et copier un fichier
cible = Path("exports/tries/factures")
cible.mkdir(parents=True, exist_ok=True)
shutil.copy2(Path("vrac/FACT_01.txt"), cible / "fact_01.txt")
```

</div>

<div>

### Boîte à outils arborescence

| Commande | Rôle |
| :--- | :--- |
| `racine.rglob("*.log")` | Cherche dans `racine` **et tous ses sous-dossiers** |
| `fichier.parent.name` | Nom du sous-dossier immédiat (ex. `"lyon"`) |
| `d.mkdir(parents=True, exist_ok=True)` | Crée le dossier et ses parents sans erreur s'il existe déjà |
| `shutil.copy2(src, dst)` | Copie le fichier (en gardant l'original intact !) |

<div class="tip"><strong>Prudence :</strong> privilégiez <code>shutil.copy2()</code> vers <code>exports/</code> plutôt que <code>rename()</code> sur les sources tant que votre script n'est pas validé.</div>

</div>

<div class="doc-footer">Documentation officielle Python : <a href="https://docs.python.org/fr/3/library/pathlib.html#pathlib.Path.rglob">Path.rglob()</a> · <a href="https://docs.python.org/fr/3/library/pathlib.html#pathlib.Path.mkdir">Path.mkdir()</a> · <a href="https://docs.python.org/fr/3/library/shutil.html#shutil.copy2">shutil.copy2()</a></div>

---

<!-- _class: recap -->

## Module 5 : l'essentiel à retenir

1. **`for`** parcourt naturellement une liste, les lignes d'un fichier ou les résultats de `rglob()`.
2. **`range()`** génère des suites de nombres (fin exclue) ; **`enumerate(..., start=1)`** associe à chaque ligne son numéro.
3. **Accumulation** : initialisez toujours vos totaux et dictionnaires *avant* la boucle, puis comptez avec `d[k] = d.get(k, 0) + 1`.
4. **`continue` / `break`** filtrent les cas inutiles et arrêtent la recherche dès le premier résultat voulu.
5. **Arborescences** : combinez `rglob()`, `parent.name`, `mkdir(parents=True, exist_ok=True)` et `shutil.copy2()` pour automatiser le rangement de dossiers entiers.

<div class="doc-footer">Documentation officielle Python : <a href="https://docs.python.org/fr/3/tutorial/controlflow.html">Boucles et contrôle de flux</a> · <a href="https://docs.python.org/fr/3/library/pathlib.html">pathlib</a> · <a href="https://docs.python.org/fr/3/library/shutil.html">shutil</a></div>

---

<!-- _class: practice -->

## TP 5.1 : Inventorier tous les CSV dans `agences/`

**Situation :** les ventes du trimestre sont éclatées dans 5 sous-dossiers sous `donnees/velocite_france/agences/`. Avant de calculer les chiffres d'affaires, vérifiez combien de fichiers et combien de lignes de ventes (hors en-têtes) chaque agence a transmis.

Utilisez `sorted(Path("donnees/velocite_france/agences").rglob("*.csv"))` :
1. Comptez dans deux dictionnaires le nombre de fichiers et le nombre de lignes de données (`len(splitlines()) - 1`) par agence (`fichier.parent.name`).
2. Calculez le nombre total de lignes de ventes sur tout le réseau.

**Résultat attendu**

| Agence | Fichiers CSV | Lignes de ventes |
| :--- | ---: | ---: |
| `bordeaux` | 3 | 16 |
| `lille` | 3 | 13 |
| `lyon` | 3 | 16 |
| `marseille` | 3 | 12 |
| `nantes` | 3 | 13 |
| **Total réseau** | **15** | **70** |

---

<!-- _class: practice -->

## TP 5.2 : Auditer les journaux des bornes de recharge

**Situation :** le dossier `donnees/velocite_france/logs_bornes/` contient 3 sous-dossiers mensuels (`2026-01`, `2026-02`, `2026-03`) remplis de fichiers `.log` au format :
`2026-01-14 16:40:19 | LILLE | ERROR | Echec lecture badge RFID`

Parcourez tous les fichiers avec `rglob("*.log")` et découpez chaque ligne sur `"|"` (en nettoyant avec `.strip()`) :
1. Comptez le nombre de lignes pour chaque niveau (`INFO`, `WARNING`, `ERROR`, `CRITICAL`).
2. Comptez le nombre total d'incidents graves (`ERROR` + `CRITICAL`) par agence.

**Résultat attendu**

```text
Niveaux : {'INFO': 10, 'WARNING': 5, 'ERROR': 6, 'CRITICAL': 2}
Incidents (ERROR + CRITICAL) par agence : {'LILLE': 1, 'LYON': 4, 'MARSEILLE': 3}
```

---

<!-- _class: practice -->

## TP 5.3 : Localiser la première panne critique (`break` / `continue`)

**Situation :** l'équipe maintenance veut retrouver **la toute première panne `CRITICAL`** survenue au T1 2026 afin d'identifier la date d'apparition du problème.

Parcourez `sorted(Path("donnees/velocite_france/logs_bornes").rglob("*.log"))`, puis chaque ligne avec `enumerate(..., start=1)` :
1. Ignorez immédiatement les lignes contenant `"| INFO |"` avec `continue`.
2. Dès que vous rencontrez `"| CRITICAL |"`, affichez le chemin relatif du fichier, le numéro de ligne et le message, puis **interrompez les boucles** avec `break`.

**Résultat attendu**

```text
Fichier : logs_bornes/2026-02/bornes_marseille.log (ligne 3)
Message : 2026-02-14 19:22:50 | MARSEILLE | CRITICAL | Coupure alimentation generale station M02
```

---

<!-- _class: practice -->

## TP 5.4 : Ranger automatiquement `vrac_depot/` dans `exports/depot_trie/`

**Situation :** en combinant votre boucle et la règle de routage du TP 4.4, automatisez le rangement complet de `donnees/velocite_france/vrac_depot/` !

Pour chaque fichier de `vrac_depot/` :
1. Ignorez (et comptez) les fichiers `.tmp`.
2. Classez les autres fichiers dans les sous-dossiers `factures`, `devis`, `rapports` ou `autres` sous `donnees/velocite_france/exports/depot_trie/`.
3. Créez automatiquement le sous-dossier (`mkdir(parents=True, exist_ok=True)`) et copiez le fichier avec `shutil.copy2()` en normalisant son nom en **minuscules**.
4. Affichez le bilan par catégorie.

**Résultat attendu**

```text
Bilan du rangement : {'factures': 4, 'devis': 3, 'rapports': 2, 'autres': 3, 'ignores_tmp': 2}
```

---

<!-- _class: lead -->

# 6. Fonctions, gestion d'erreurs et fichiers structurés

Fonctions `def`, exceptions `try / except`, modules `csv` et `zipfile`

---

<!-- _class: split cmd -->

## Définir une fonction avec `def` et `return`

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">def / return</span> <strong>Intention :</strong> regrouper un traitement sous un nom clair pour le réutiliser sur plusieurs fichiers ou agences.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>def nom_fonction(param1, param2):</code> … <code>return resultat</code></div>
</div>

<div>

```python
def calculer_ttc(montant_ht, taux_tva=20):
    """Calcule un montant TTC arrondi à 2 décimales."""
    return round(montant_ht * (1 + taux_tva / 100), 2)

a = calculer_ttc(100)       # utilise taux_tva=20 -> 120.0
b = calculer_ttc(100, 5.5)  # 105.5
print(a, b)
```

</div>

<div>

### `return` vs `print()` : ne pas confondre !
- `print()` **affiche** à l'écran puis oublie la valeur.
- `return` **renvoie** le résultat au programme appelant pour qu'on puisse le stocker, le sommer ou l'écrire dans un fichier.
- Sans `return`, une fonction renvoie automatiquement `None`.

<div class="tip"><strong>Règle de conception :</strong> une bonne fonction fait <em>une chose précise</em>, reçoit ses données par ses paramètres et renvoie un résultat exploitable.</div>

</div>

<div class="doc-footer">Documentation officielle Python : <a href="https://docs.python.org/fr/3/tutorial/controlflow.html">Définir des fonctions</a> · <a href="https://docs.python.org/fr/3/reference/compound_stmts.html#function-definitions">Référence — def</a></div>

---

<!-- _class: split cmd -->

## Clauses de garde, valeurs par défaut et *docstrings*

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">docstring / guard return</span> <strong>Intention :</strong> documenter le contrat d'une fonction et sortir immédiatement en cas d'entrée invalide.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>"""Description."""</code> · <code>if not chemin.exists(): return {}</code></div>
</div>

<div>

```python
def taux_atteinte(ca_ht, objectif_ht):
    """Renvoie le % d'atteinte, ou None si objectif <= 0."""
    if objectif_ht <= 0:
        return None
    return round(ca_ht / objectif_ht * 100, 1)

print(taux_atteinte(43754, 38000))  # 115.1
print(taux_atteinte(5000, 0))       # None
```

</div>

<div>

### Bonnes pratiques de fonctions
1. **Docstring** : la chaîne placée sur la 1re ligne décrit le rôle, les paramètres et les cas particuliers (visible avec `help(taux_atteinte)`).
2. **Clause de garde avec `return`** : le code reste plat et lisible, sans imbriquer un gros `else`.
3. **Paramètres avec défaut** : toujours placés **après** les paramètres obligatoires.

<div class="warn"><strong>Attention :</strong> n'utilisez jamais une liste ou un dictionnaire vide comme valeur par défaut (<code>def f(a=[]):</code>) ; utilisez <code>None</code>.</div>

</div>

<div class="doc-footer">Documentation officielle Python : <a href="https://docs.python.org/fr/3/tutorial/controlflow.html">Chaînes de documentation (docstrings) et valeurs par défaut</a></div>

---

<!-- _class: split cmd -->

## Résister aux données sales avec `try / except`

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">try / except</span> <strong>Intention :</strong> intercepter une erreur prévisible (texte non numérique, fichier absent) sans faire planter tout le script.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>try: ... except ValueError: ...</code></div>
</div>

<div>

Dans les exports CSV réels, une cellule peut contenir `"N/A"`, `"??"` ou `"erreur"`. Sans protection, `float("??")` arrête brutalement tout le programme.

```python
valeurs = ["1450.00", "??", "520.00", "N/A"]
total = 0.0
erreurs = 0

for texte in valeurs:
    try:
        total += float(texte)
    except ValueError:
        erreurs += 1

print(f"Total : {total} | Erreurs : {erreurs}")
# Total : 1970.0 | Erreurs : 2
```

</div>

<div>

### Exceptions courantes à connaître

| Exception | Cause typique |
| :--- | :--- |
| `ValueError` | Conversion impossible (`int("N/A")`, `float("??")`) |
| `FileNotFoundError` | Chemin de fichier inexistant |
| `KeyError` | Clé absente dans un dictionnaire |
| `ZeroDivisionError` | Division par `0` |

<div class="warn"><strong>Précisez toujours le type d'erreur :</strong> écrivez <code>except ValueError:</code> plutôt qu'un <code>except:</code> nu qui masquerait vos propres bugs de code.</div>

</div>

<div class="doc-footer">Documentation officielle Python : <a href="https://docs.python.org/fr/3/tutorial/errors.html">Erreurs et exceptions</a> · <a href="https://docs.python.org/fr/3/library/exceptions.html">Exceptions natives</a></div>

---

<!-- _class: split cmd -->

## Lire et écrire des CSV propres : `with` et le module `csv`

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">with open / csv</span> <strong>Intention :</strong> lire des colonnes par leur nom (<code>DictReader</code>) et écrire un CSV conforme (<code>writer</code>) en fermant le fichier automatiquement.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>with chemin.open(encoding="utf-8", newline="") as f:</code> · <code>csv.DictReader(f, delimiter=";")</code></div>
</div>

<div>

### Lire avec `csv.DictReader`
Chaque ligne devient un dictionnaire indexé par les noms d'en-têtes :

```python
import csv
from pathlib import Path

with Path("atelier/ventes.csv").open(encoding="utf-8", newline="") as f:
    for ligne in csv.DictReader(f, delimiter=";"):
        print(ligne["sku"], ligne["prix_ht"])
```

</div>

<div>

### Écrire avec `csv.writer`

```python
sortie = Path("exports/bilan.csv")
with sortie.open("w", encoding="utf-8", newline="") as f:
    ecrivain = csv.writer(f, delimiter=";")
    ecrivain.writerow(["ville", "ca_ht"])
    ecrivain.writerow(["Lyon", "43754.00"])
```

<div class="note"><strong>Pourquoi <code>with</code> et <code>newline=""</code> ?</strong> Le bloc <code>with</code> ferme automatiquement le fichier même en cas d'erreur, et <code>newline=""</code> évite les lignes vides parasites dans les CSV sous Windows.</div>

</div>

<div class="doc-footer">Documentation officielle Python : <a href="https://docs.python.org/fr/3/library/csv.html">Module csv</a> · <a href="https://docs.python.org/fr/3/library/functions.html#open">open()</a> · <a href="https://docs.python.org/fr/3/reference/compound_stmts.html#the-with-statement">Instruction with</a></div>

---

<!-- _class: split cmd -->

## Inspecter et extraire une archive `.zip` avec `zipfile`

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">zipfile.ZipFile</span> <strong>Intention :</strong> consulter le contenu d'une archive ZIP reçue d'un partenaire et l'extraire proprement par code.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>with zipfile.ZipFile(chemin, "r") as zf:</code> · <code>zf.namelist()</code> · <code>zf.extractall(dossier)</code></div>
</div>

<div>

Les prestataires et plateformes livrent très souvent des lots de fichiers compressés au format `.zip`. Le module standard `zipfile` les traite directement sans outil externe :

```python
from pathlib import Path
import zipfile

archive = Path("imports/lot.zip")
dossier_cible = Path("exports/lot_extrait")

with zipfile.ZipFile(archive, "r") as zf:
    print("Fichiers :", sorted(zf.namelist()))
    zf.extractall(dossier_cible)
```

</div>

<div>

### Opérations utiles sur une archive `ZipFile`

| Méthode | Rôle |
| :--- | :--- |
| `zf.namelist()` | Liste des noms de fichiers contenus dans le ZIP |
| `zf.infolist()` | Détails de chaque fichier (taille compressée / réelle) |
| `zf.extractall(dir)` | Extrait tout le contenu dans `dir` |
| `zf.read("a.txt")` | Lit un fichier directement en mémoire (octets) |

<div class="tip">Une fois l'archive extraite dans <code>exports/</code>, vous retrouvez vos outils habituels (<code>Path.glob("*.csv")</code> et <code>csv.DictReader</code>) pour analyser son contenu !</div>

</div>

<div class="doc-footer">Documentation officielle Python : <a href="https://docs.python.org/fr/3/library/zipfile.html">Module zipfile — Manipulation d'archives ZIP</a></div>

---

<!-- _class: recap -->

## Module 6 : l'essentiel à retenir

1. **Fonctions (`def`)** : renvoyez vos résultats avec `return`, documentez avec une *docstring* et protégez les cas limites par des clauses de garde.
2. **Robustesse (`try / except`)** : ciblez l'exception attendue (`ValueError`, `FileNotFoundError`) pour isoler les lignes corrompues sans interrompre le lot.
3. **Fichiers CSV** : ouvrez avec `with chemin.open(encoding="utf-8", newline="") as f:` puis utilisez `csv.DictReader` (lecture par nom de colonne) et `csv.writer` (écriture).
4. **Archives ZIP** : `zipfile.ZipFile` permet d'inspecter (`namelist()`) et d'extraire (`extractall()`) une livraison partenaire dans un script 100 % automatisé.

<div class="doc-footer">Documentation officielle Python : <a href="https://docs.python.org/fr/3/tutorial/errors.html">Erreurs et exceptions</a> · <a href="https://docs.python.org/fr/3/library/csv.html">csv</a> · <a href="https://docs.python.org/fr/3/library/zipfile.html">zipfile</a></div>

---

<!-- _class: practice -->

## TP 6.1 : Écrire `charger_catalogue(chemin)` avec `csv.DictReader`

**Situation :** plusieurs traitements ont besoin des informations du catalogue (`donnees/velocite_france/referentiel/catalogue.csv`, séparateur `;`).

Écrivez une fonction `charger_catalogue(chemin)` (avec *docstring* et clause de garde si `not chemin.exists()`) qui :
1. Lit le fichier avec `csv.DictReader(f, delimiter=";")`.
2. Renvoie un dictionnaire `{sku: {"nom": ..., "categorie": ..., "prix_ht": float(...), "tva_pct": int(...), "stock_securite": int(...)}}`.
3. Vérifiez son fonctionnement en affichant le nombre total de produits et la fiche du `"VAE-CARGO-01"`.

**Résultat attendu**

```text
Produits chargés : 12
VAE-CARGO-01 -> VAE Cargo Famille Longtail | Catégorie : VAE | 2850.00 EUR HT
```

---

<!-- _class: practice compact -->

## TP 6.2 : Consolider les 15 CSV d'`agences/` malgré les lignes sales

**Situation :** les 15 CSV dans `donnees/velocite_france/agences/` contiennent des commandes annulées (`ANNULE`, `Annule`), de la casse mixte (` Paye `) et des lignes corrompues (`N/A`, `??`, `erreur`, quantités `<= 0` ou prix `<= 0`).

Écrivez `analyser_fichier_ventes(chemin)` qui ignore les statuts différents de `"paye"` (après `.strip().lower()`), intercepte `ValueError` sur `int()` / `float()`, écarte `qte <= 0` ou `prix <= 0`, et renvoie `{"ca_ht": ..., "nb_valides": ..., "nb_annulees": ..., "nb_erreurs": ...}`. Appliquez-la aux 15 fichiers pour consolider par agence.

**Résultat attendu**

| Agence | CA HT valide | Ventes valides | Annulées | Erreurs |
| :--- | ---: | ---: | ---: | ---: |
| `bordeaux` | 28 090.00 € | 13 | 2 | 1 |
| `lille` | 22 055.00 € | 11 | 1 | 1 |
| `lyon` | 43 754.00 € | 13 | 1 | 2 |
| `marseille` | 18 230.00 € | 10 | 1 | 1 |
| `nantes` | 28 045.00 € | 11 | 1 | 1 |
| **Total réseau** | **140 174.00 €** | **58** | **6** | **6** |

---

<!-- _class: practice -->

## TP 6.3 : Inspecter, extraire et analyser `retours_sav_t1_2026.zip`

**Situation :** le prestataire SAV a livré `donnees/velocite_france/imports/retours_sav_t1_2026.zip`. On vous demande d'en extraire le contenu dans `exports/sav_extrait/` et d'établir le bilan des retours du trimestre.

Écrivez une fonction qui :
1. Liste les fichiers de l'archive (`sorted(zf.namelist())`) et les extrait dans `exports/sav_extrait/`.
2. Parcourt les fichiers `*.csv` extraits (attention : février est vide de données, et mars contient une ligne `INCONNU` à capturer via `try / except ValueError`).
3. Calcule le nombre de retours valides, le nombre d'erreurs, le coût total HT et le décompte par motif.

**Résultat attendu**

```text
Archive : ['manifeste.txt', 'retours_2026-01.csv', 'retours_2026-02.csv', 'retours_2026-03.csv']
Retours valides : 9 | Lignes corrompues : 1 | Coût total SAV : 1075.00 EUR HT
Par motif : {'Batterie': 3, 'Freins': 3, 'Derailleur': 1, 'Moteur': 2}
```

---

<!-- _class: practice compact -->

## TP 6.4 : Générer `exports/synthese_agences.csv`

**Situation :** la direction souhaite ouvrir dans un tableur un fichier CSV propre récapitulant la performance T1 des 5 agences.

Écrivez une fonction qui croise la consolidation du TP 6.2 avec les responsables et objectifs de `referentiel/agences.txt`, puis génère `donnees/velocite_france/exports/synthese_agences.csv` (séparateur `;`, UTF-8, trié par agence).

**Résultat attendu (`exports/synthese_agences.csv`)**

```text
agence;responsable;ca_ht;objectif_t1_ht;taux_atteinte_pct;nb_erreurs
Bordeaux;Claire Moreau;28090.00;32000.00;87.8;1
Lille;Karim Benali;22055.00;26000.00;84.8;1
Lyon;Sophie Laurent;43754.00;38000.00;115.1;2
Marseille;Thomas Girard;18230.00;29000.00;62.9;1
Nantes;Nadia Petit;28045.00;24000.00;116.9;1
```

---

<!-- _class: lead -->

# 7. Compréhensions, tri avancé et synthèse

Compréhensions de collections, tri avec `key=` et fonctions `any()` / `all()`

---

<!-- _class: split cmd -->

## Compréhensions de liste (*list comprehensions*)

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">[expr for x in it if cond]</span> <strong>Intention :</strong> construire une nouvelle liste filtrée ou transformée en une seule expression claire.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>[p.name for p in dossier.glob("*.txt") if p.stat().st_size &gt; 0]</code></div>
</div>

<div>

### Avec une boucle classique
```python
prix_ht = [9.5, 34.0, 45.0]
ttc_eleves = []
for p in prix_ht:
    if p >= 20:
        ttc_eleves.append(round(p * 1.2, 2))
```

### En compréhension de liste
```python
ttc_eleves = [round(p * 1.2, 2) for p in prix_ht if p >= 20]
# [40.8, 54.0]
```

</div>

<div>

### Comment la lire en français ?
> « Calculer `round(p * 1.2, 2)` **pour chaque** `p` dans `prix_ht` **si** `p >= 20`. »

### Très pratique avec `pathlib`
```python
noms_csv = [f.name for f in sorted(dossier.glob("*.csv"))]
```

<div class="warn"><strong>Lisibilité d'abord :</strong> si votre compréhension dépasse une ligne simple ou imbrique plusieurs conditions complexes, revenez à une boucle <code>for</code> classique.</div>

</div>

<div class="doc-footer">Documentation officielle Python : <a href="https://docs.python.org/fr/3/tutorial/datastructures.html">Compréhensions de listes</a></div>

---

<!-- _class: split cmd -->

## Compréhensions d'ensemble et de dictionnaire

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">{x ...} / {k: v ...}</span> <strong>Intention :</strong> extraire des valeurs uniques ou bâtir un dictionnaire récapitulatif en une ligne.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>{p["categorie"] for p in produits}</code> · <code>{d.name: len(list(d.glob("*.csv"))) for d in ...}</code></div>
</div>

<div>

### Ensemble en compréhension (`set`)
Élimine automatiquement les doublons :
```python
produits = [
    {"nom": "Pneu", "cat": "Pièce"},
    {"nom": "Chambre", "cat": "Pièce"},
    {"nom": "Casque", "cat": "Accessoire"},
]
categories = {p["cat"] for p in produits}
# {'Pièce', 'Accessoire'}
```

</div>

<div>

### Dictionnaire en compréhension (`dict`)
Construit directement des paires `clé: valeur` :
```python
tarifs_ttc = {
    p["nom"]: round(p["prix"] * 1.2, 2)
    for p in catalogue
}
```

Très utile pour résumer un dossier :
```python
nb_csv = {
    d.name: len(list(d.glob("*.csv")))
    for d in sorted(racine.iterdir())
    if d.is_dir()
}
```

</div>

<div class="doc-footer">Documentation officielle Python : <a href="https://docs.python.org/fr/3/tutorial/datastructures.html">Compréhensions d'ensembles et de dictionnaires</a></div>

---

<!-- _class: split cmd -->

## Tri personnalisé avec `sorted(..., key=...)`

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">sorted(..., key=...)</span> <strong>Intention :</strong> trier des dictionnaires, des tuples ou des fichiers selon un critère choisi (montant, taille, double critère).</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>sorted(items, key=lambda x: x[1], reverse=True)</code></div>
</div>

<div>

`key` attend une petite fonction qui renvoie la **clé de comparaison** pour chaque élément. On peut utiliser une fonction `def` ou une fonction anonyme `lambda` :

```python
ca = {"Lyon": 43754, "Lille": 22055, "Nantes": 28045}

# Trier du plus grand CA au plus petit
top = sorted(ca.items(), key=lambda item: item[1], reverse=True)
# [('Lyon', 43754), ('Nantes', 28045), ('Lille', 22055)]
```

</div>

<div>

### Double critère (départage en cas d'égalité)

En renvoyant un **tuple** dans `key`, on trie sur un 1er critère décroissant (`-valeur`) puis un 2e croissant (`nom`) :

```python
classement = sorted(
    ca.items(),
    key=lambda item: (-item[1], item[0])
)
```

Même principe sur des fichiers (par taille décroissante) :
```python
plus_gros = sorted(fichiers, key=lambda p: p.stat().st_size, reverse=True)
```

</div>

<div class="doc-footer">Documentation officielle Python : <a href="https://docs.python.org/fr/3/howto/sorting.html">Guide pour le tri (Sorting HOW TO)</a> · <a href="https://docs.python.org/fr/3/library/functions.html#sorted">sorted()</a></div>

---

<!-- _class: split cmd -->

## Contrôles qualité globaux avec `any()` et `all()`

<div class="cmd-card">
  <div class="cmd-head"><span class="cmd-tag">any() / all()</span> <strong>Intention :</strong> vérifier en une expression si <em>au moins un</em> élément ou <em>tous</em> les éléments respectent une règle.</div>
  <div class="cmd-usage"><strong>Usage :</strong> <code>all(cond for x in collection)</code> · <code>any(cond for x in collection)</code></div>
</div>

<div>

```python
taux = [87.8, 84.8, 115.1, 62.9, 116.9]

# Toutes les agences dépassent-elles 60 % ?
print(all(t >= 60 for t in taux))     # True

# Toutes les agences dépassent-elles 100 % ?
print(all(t >= 100 for t in taux))    # False

# Au moins une agence dépasse-t-elle 100 % ?
print(any(t >= 100 for t in taux))    # True
```

</div>

<div>

### Utilité dans un audit automatique
- **`all(...)`** contrôle une exigence obligatoire sur l'ensemble d'un lot (ex. *« toutes les agences ont-elles bien envoyé 3 fichiers ? »*).
- **`any(...)`** déclenche une alerte dès qu'une seule anomalie existe (ex. *« existe-t-il au moins un produit du catalogue jamais vendu ? »*).

<div class="note">Les deux fonctions pratiquent le <strong>court-circuit</strong> : <code>all()</code> s'arrête dès le 1er <code>False</code> et <code>any()</code> dès le 1er <code>True</code>.</div>

</div>

<div class="doc-footer">Documentation officielle Python : <a href="https://docs.python.org/fr/3/library/functions.html#all">all()</a> · <a href="https://docs.python.org/fr/3/library/functions.html#any">any()</a></div>

---

<!-- _class: recap -->

## Module 7 : l'essentiel à retenir

1. **Compréhensions** : `[...]`, `{...}` et `{k: v ...}` construisent, filtrent et transforment des collections de manière concise et lisible.
2. **Tri sur mesure** : `sorted(..., key=lambda x: (-x[1], x[0]))` classe proprement des agences, produits ou fichiers selon un ou plusieurs critères.
3. **Contrôles globaux** : `all()` vérifie que tout le lot est conforme ; `any()` repère l'existence d'au moins un cas particulier ou une alerte.
4. **Pipeline complet** : vos scripts savent désormais **lire une arborescence**, **extraire un ZIP**, **nettoyer et croiser**, puis **écrire des livrables CSV/texte** reproductibles.

<div class="doc-footer">Documentation officielle Python : <a href="https://docs.python.org/fr/3/tutorial/datastructures.html">Compréhensions</a> · <a href="https://docs.python.org/fr/3/howto/sorting.html">Guide du tri</a> · <a href="https://docs.python.org/fr/3/library/functions.html">Fonctions natives</a></div>

---

<!-- _class: practice -->

## TP 7.1 : Filtrer et résumer en 3 compréhensions

**Situation :** vous préparez des indicateurs rapides d'inventaire sur le dossier `donnees/velocite_france/` en une expression par question.

Écrivez :
1. Une **compréhension de liste** : noms triés des fichiers `.txt` de `vrac_depot/` dont la taille dépasse `100` octets.
2. Une **compréhension d'ensemble** : catégories distinctes présentes dans le catalogue (`charger_catalogue`).
3. Une **compréhension de dictionnaire** : `{nom_agence: nb_fichiers_csv}` pour chaque sous-dossier de `agences/`.

**Résultat attendu**

```text
Fichiers .txt > 100 octets : 8 (seul note_reunion_03.txt est écarté)
Catégories (4) : ['Accessoire', 'Batterie & Charge', 'VAE', 'Velo Classique']
Exports CSV par agence : {'bordeaux': 3, 'lille': 3, 'lyon': 3, 'marseille': 3, 'nantes': 3}
```

---

<!-- _class: practice -->

## TP 7.2 : Classer les agences et le Top 3 des produits

**Situation :** la direction commerciale prépare le comité trimestriel et demande deux classements précis à partir des ventes valides consolidées sur les 15 CSV d'`agences/` :
1. Le **classement des 5 agences** par CA HT décroissant (et nom croissant en cas d'égalité).
2. Le **Top 3 des SKU** générant le plus de chiffre d'affaires HT, enrichi de leur nom issu du catalogue.

**Résultat attendu**

| Rang | Agence (CA HT) | Top 3 Produits (CA HT) |
| :---: | :--- | :--- |
| 1 | `lyon` — 43 754.00 € | `VAE-URB-01` (VAE Urbain City 28) — 39 150.00 € |
| 2 | `bordeaux` — 28 090.00 € | `VAE-VTC-02` (VAE Tout-Chemin Explorer) — 28 350.00 € |
| 3 | `nantes` — 28 045.00 € | `VAE-CARGO-01` (VAE Cargo Famille Longtail) — 25 650.00 € |
| 4 | `lille` — 22 055.00 € | — |
| 5 | `marseille` — 18 230.00 € | — |

---

<!-- _class: practice -->

## TP 7.3 : Contrôles qualité globaux avec `any()` et `all()`

**Situation :** avant d'envoyer le rapport trimestriel à la direction, votre script lance trois contrôles automatiques :
1. **Complétude des dépôts** : toutes les agences ont-elles bien fourni au moins 3 fichiers CSV (`all(...)`) ?
2. **Performance** : au moins une agence a-t-elle atteint ou dépassé 100 % de son objectif T1 (`any(...)`) ?
3. **Catalogue dormant** : existe-t-il au moins un SKU présent dans `referentiel/catalogue.csv` qui n'apparaît dans **aucune** vente valide du T1 (`any(...)`) ? Si oui, affichez-le !

**Résultat attendu**

```text
Toutes les agences ont >= 3 CSV : True
Au moins une agence >= 100% obj : True
Existe un SKU jamais vendu      : True -> ['ACC-POM-04']
```

---

<!-- _class: practice compact -->

## TP 7.4 (Synthèse) : Générer le rapport d'audit T1 2026

**Situation :** assemblez l'ensemble de vos fonctions dans un script final qui génère le fichier texte `donnees/velocite_france/exports/rapport_audit_t1_2026.txt` destiné au comité de direction de VéloCité France.

Le rapport doit rassembler automatiquement :
1. Le **CA HT consolidé du réseau** (`140 174.00 €`), l'agence n°1 en CA (`Lyon`) et l'agence n°1 en taux d'atteinte (`Nantes`).
2. Le nombre de **lignes de ventes corrompues** (`6`) et le **SKU jamais vendu** (`ACC-POM-04`).
3. Les **écarts logistiques** : 4 commandes expédiées non facturées et 3 facturées non expédiées.
4. Le bilan **bornes de recharge** (8 incidents `ERROR` + `CRITICAL`, dont 1re critique à Marseille le `2026-02-14`) et le bilan **SAV** extrait du ZIP (9 retours valides, `1 075.00 € HT`, 1 ligne corrompue).

**Contrôle attendu :** le fichier `exports/rapport_audit_t1_2026.txt` existe, est lisible en UTF-8 et reprend exactement les indicateurs vérifiés ci-dessus.

---

<!-- _class: recap compact -->

## Récapitulatif général du cours

| Module | Syntaxe et notions du langage | Fonctions natives et méthodes | Bibliothèque standard |
| :--- | :--- | :--- | :--- |
| **1. Bases et fichiers** | `=`, `int`, `float`, `str`, `bool`, `None`, `+ - * / // % **`, f-strings | `type()`, `int()`, `float()`, `round()`, `.strip()`, `.lower()`, `.title()`, `.replace()`, `.split()`, `.join()` | `pathlib.Path`, `.exists()`, `.name`, `.stem`, `.suffix`, `.stat()`, `.read_text()`, `.write_text()` |
| **2. Séquences et dossiers** | `list` (`[...]`), `tuple` (`(...)`), indexation, tranches `[a:b]`, déballage | `len()`, `sum()`, `min()`, `max()`, `sorted()`, `.append()`, `.remove()`, `.copy()`, `.splitlines()` | `Path.iterdir()`, `Path.glob()` |
| **3. Ensembles et dictionnaires** | `set` (`\|`, `&`, `-`, `^`, `<=`), `dict` (`{k: v}`), imbrication | `set()`, `.add()`, `.discard()`, `.get()`, `.keys()`, `.values()`, `.items()`, `.pop()`, `in` | — |
| **4. Conditions** | `== != < <= > >=`, `and`, `or`, `not`, `if / elif / else`, `is None`, gardes | Valeurs *truthy* / *falsy*, `.startswith()` | `Path.is_file()`, `Path.is_dir()` |
| **5. Boucles et arborescence** | `for`, `while`, `break`, `continue`, accumulateurs et compteurs | `range()`, `enumerate(..., start=1)` | `Path.rglob()`, `Path.mkdir()`, `shutil.copy2()` |
| **6. Fonctions et formats** | `def`, `return`, valeurs par défaut, *docstrings*, `try / except`, `with` | `open()`, `ValueError`, `FileNotFoundError`, `KeyError` | `csv.DictReader`, `csv.writer`, `zipfile.ZipFile` |
| **7. Compréhensions et tri** | Compréhensions `[...]`, `{...}`, `{k: v ...}`, `lambda` | `sorted(..., key=..., reverse=True)`, `any()`, `all()` | Combinaison `pathlib`, `csv`, `zipfile` |

<div class="doc-footer">Documentation officielle Python : <a href="https://docs.python.org/fr/3/tutorial/index.html">Tutoriel Python</a> · <a href="https://docs.python.org/fr/3/library/stdtypes.html">Types natifs</a> · <a href="https://docs.python.org/fr/3/library/functions.html">Fonctions natives</a> · <a href="https://docs.python.org/fr/3/library/index.html">Bibliothèque standard</a></div>
