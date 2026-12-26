# Guide de l'enseignant — Les fondamentaux de Python

Ce document accompagne le diaporama [fondamentaux-python.md](./fondamentaux-python.md) (**84 diapositives**, **7 modules**, **28 travaux pratiques**). Il rassemble :

- des repères d'animation pour chaque module ;
- les erreurs fréquentes des débutants et la manière de les débloquer ;
- **le corrigé Python complet et vérifié pour chacun des 28 travaux pratiques** sur le dossier d'entreprise **VéloCité France** (`donnees/velocite_france/`).

---

## Repères d'animation généraux

### Les deux univers pédagogiques

1. **L'Atelier du Coin (exemples de cours)** : un petit atelier de 3 produits (`Chambre à air` 9.50 €, `Pneu route` 34.00 €, `Casque urbain` 45.00 €) et de courts extraits de fichiers. Les étudiants peuvent vérifier chaque résultat de tête avant d'exécuter le code.
2. **VéloCité France (travaux pratiques)** : une entreprise réaliste de 5 agences (*Bordeaux, Lille, Lyon, Marseille, Nantes*) matérialisée dans [`donnees/velocite_france/`](../donnees/velocite_france/) (44 fichiers répartis en 6 dossiers + 1 archive `.zip`).

### Réinitialiser le dossier de travail

Tous les scripts d'écriture ciblent `donnees/velocite_france/exports/`. Si un étudiant modifie ou supprime un fichier source par erreur, il peut restaurer l'état exact initial à tout moment depuis la racine du dépôt :

```bash
python3 donnees/reinitialiser_velocite.py
```

### Conseil de posture

- Montrez au moins une fois au Module 1 comment cliquer sur un lien **Documentation officielle Python** en bas de diapositive (`docs.python.org/fr/3/`) pour habituer les étudiants à vérifier la signature et le comportement d'une méthode.
- Invitez les étudiants à **ouvrir les fichiers réels dans VS Code** (`vrac_depot/`, `agences/`, `logistique/`, `logs_bornes/`) avant d'écrire la première ligne de code.
- Tous les corrigés ci-dessous s'exécutent depuis la **racine du dépôt**, avec `BASE = Path("donnees/velocite_france")`.

---

## Module 1 : Variables, texte, calculs et premier fichier (`pathlib`)

### Repères d'animation et points de vigilance
- **Piège fréquent 1 :** confondre `"3" * 2` (`"33"`) et `int("3") * 2` (`6`). Faire tester en direct.
- **Piège fréquent 2 :** oublier de réaffecter après une méthode `str` (`texte.strip()` seul ne modifie pas `texte`).
- **Piège fréquent 3 :** exécuter le script depuis un mauvais répertoire courant, ce qui provoque `FileNotFoundError` sur `Path("donnees/velocite_france")`. Montrer `Path.cwd()` si besoin.

### Corrigé TP 1.1 : Inspecter la fiche urgente de Lyon

```python
from pathlib import Path

fichier = Path("donnees/velocite_france/vrac_depot/NOTE_URGENTE_lyon.txt")

print("Existe :", fichier.exists())
print(f"Nom : {fichier.name} | Radical : {fichier.stem} | Extension : {fichier.suffix}")
print(f"Taille : {fichier.stat().st_size} octets")
print("Contenu :", fichier.read_text(encoding="utf-8").rstrip("\n"))
```

### Corrigé TP 1.2 : Nettoyer et chiffrer la commande urgente

```python
from pathlib import Path

fichier = Path("donnees/velocite_france/vrac_depot/NOTE_URGENTE_lyon.txt")
texte = fichier.read_text(encoding="utf-8").strip()
morceaux = texte.split("|")

client = morceaux[0].split(":")[1].strip()
produit = morceaux[1].split(":")[1].strip().title()
quantite = int(morceaux[2].split(":")[1].strip())
prix_ht = float(morceaux[3].split(":")[1].strip())
remise_pct = float(morceaux[4].split(":")[1].strip().replace("%", ""))

ht_brut = quantite * prix_ht
remise_eur = ht_brut * remise_pct / 100
ht_net = ht_brut - remise_eur
tva_eur = ht_net * 0.20
ttc = ht_net + tva_eur

print(f"Client : {client} | Produit : {produit} (x{quantite})")
print(f"HT brut : {ht_brut:.2f} EUR | Remise ({remise_pct:.0f}%) : {remise_eur:.2f} EUR")
print(f"HT net : {ht_net:.2f} EUR | TVA (20%) : {tva_eur:.2f} EUR | TTC : {ttc:.2f} EUR")
```

### Corrigé TP 1.3 : Normaliser un nom de fichier bancal

```python
from pathlib import Path

fichier = Path("donnees/velocite_france/vrac_depot/FACT_2026-02_LILLE_021.txt")
type_doc, mois, agence, numero = fichier.stem.split("_")
nouveau_nom = f"facture_{agence.lower()}_{mois}_{numero}{fichier.suffix.lower()}"

print("Ancien nom  :", fichier.name)
print("Nouveau nom :", nouveau_nom)
```

### Corrigé TP 1.4 : Produire le devis propre dans `exports/`

```python
from pathlib import Path

sortie = Path("donnees/velocite_france/exports/devis_villeurbanne.txt")
contenu = (
    "Client : Mairie de Villeurbanne\n"
    "Produit : Vae Urbain City\n"
    "Quantite : 3\n"
    "Total HT net : 3915.00 EUR\n"
    "Total TTC : 4698.00 EUR\n"
)
sortie.write_text(contenu, encoding="utf-8")

relu = sortie.read_text(encoding="utf-8")
print(f"Fichier créé : {sortie.exists()} ({len(relu.splitlines())} lignes)")
print(relu, end="")
```

---

## Module 2 : Listes, tuples et contenu d'un dossier

### Repères d'animation et points de vigilance
- Aucune boucle `for` n'est encore nécessaire dans ce module : insistez sur `sorted(dossier.iterdir())`, `sorted(dossier.glob(...))`, les tranches `[1:]` / `[:2]` et le déballage de tuples.
- **Piège fréquent :** s'étonner que `FACT_2026-01_nantes_014.txt` arrive avant `brouillon_test.tmp` dans `sorted()`. Profitez-en pour expliquer le tri lexicographique ASCII/Unicode (majuscules avant minuscules).

### Corrigé TP 2.1 : Inventorier le dossier `vrac_depot/`

```python
from pathlib import Path

vrac = Path("donnees/velocite_france/vrac_depot")
tous = sorted(vrac.iterdir())
txts = sorted(vrac.glob("*.txt"))
tmps = sorted(vrac.glob("*.tmp"))

print(f"Total fichiers : {len(tous)} | Fichiers .txt : {len(txts)} | Fichiers .tmp : {len(tmps)}")
print("Premier fichier trié :", tous[0].name)
print("Dernier fichier trié :", tous[-1].name)
print("Temporaires trouvés  :", [tmps[0].name, tmps[1].name])
```

### Corrigé TP 2.2 : Lire et déballer le référentiel des agences

```python
from pathlib import Path

lignes = Path("donnees/velocite_france/referentiel/agences.txt").read_text(encoding="utf-8").splitlines()
entete = lignes[0]
donnees = lignes[1:]

c1, v1, r1, o1 = donnees[0].split(";")
c5, v5, r5, o5 = donnees[-1].split(";")

print("En-tête :", entete)
print("Nombre d'agences :", len(donnees))
print(f"Première : {c1} | {v1} | {r1} | Objectif : {float(o1):.2f} EUR")
print(f"Dernière : {c5} | {v5} | {r5} | Objectif : {float(o5):.2f} EUR")
```

### Corrigé TP 2.3 : Analyser le rapport hebdomadaire de Lyon

```python
from pathlib import Path

lignes = Path("donnees/velocite_france/vrac_depot/rapport_2026-01_lyon.csv").read_text(encoding="utf-8").splitlines()[1:]
montants = [
    float(lignes[0].split(";")[1]),
    float(lignes[1].split(";")[1]),
    float(lignes[2].split(";")[1]),
    float(lignes[3].split(";")[1]),
    float(lignes[4].split(";")[1]),
]

total = sum(montants)
moyenne = round(total / len(montants), 2)

print("Montants :", montants)
print(f"Total semaine : {total:.2f} EUR | Moyenne : {moyenne:.2f} EUR")
print(f"Min : {min(montants):.2f} EUR | Max : {max(montants):.2f} EUR")
print("Triés :", sorted(montants))
```

### Corrigé TP 2.4 : Explorer les sous-dossiers d'`agences/`

```python
from pathlib import Path

agences_dir = Path("donnees/velocite_france/agences")
dossiers = sorted(agences_dir.iterdir())
noms_agences = [dossiers[0].name, dossiers[1].name, dossiers[2].name, dossiers[3].name, dossiers[4].name]

csv_lyon = sorted((agences_dir / "lyon").glob("*.csv"))
deux_premiers = csv_lyon[:2]

print(f"Sous-dossiers d'agences ({len(dossiers)}) : {', '.join(noms_agences)}")
print("Exports CSV à Lyon :", len(csv_lyon))
print(f"Deux premiers mois : {deux_premiers[0].name}, {deux_premiers[1].name}")
```

---

## Module 3 : Ensembles (`set`) et dictionnaires (`dict`)

### Repères d'animation et points de vigilance
- Le TP 3.1 crée un véritable déclic : réconcilier 26 lignes d'expéditions et 22 factures prend 3 lignes de Python grâce à `set`.
- **Piège fréquent :** écrire `expedies - factures` en pensant obtenir tous les écarts (alors que cela ne donne qu'un seul sens). Comparez bien `a - b`, `b - a` et `a ^ b`.

### Corrigé TP 3.1 : Détecter les colis expédiés mais jamais facturés

```python
from pathlib import Path

logistique = Path("donnees/velocite_france/logistique")
exp_lignes = (logistique / "expeditions_t1.txt").read_text(encoding="utf-8").splitlines()
fac_lignes = (logistique / "factures_t1.txt").read_text(encoding="utf-8").splitlines()

exp_set = set(exp_lignes)
fac_set = set(fac_lignes)

doublons = len(exp_lignes) - len(exp_set)
conformes = exp_set & fac_set
exp_non_fac = sorted(exp_set - fac_set)
fac_non_exp = sorted(fac_set - exp_set)

print(f"Expéditions : {len(exp_lignes)} lignes -> {len(exp_set)} uniques ({doublons} doublons)")
print("Commandes conformes :", len(conformes))
print(f"Expédiées non facturées ({len(exp_non_fac)}) : {exp_non_fac}")
print(f"Facturées non expédiées ({len(fac_non_exp)}) : {fac_non_exp}")
```

### Corrigé TP 3.2 : Comparer les produits vendus à Lyon et Bordeaux

```python
from pathlib import Path

logistique = Path("donnees/velocite_france/logistique")
sku_lyon = set((logistique / "sku_lyon.txt").read_text(encoding="utf-8").splitlines())
sku_bdx = set((logistique / "sku_bordeaux.txt").read_text(encoding="utf-8").splitlines())

print(f"Catalogue cumulé : {len(sku_lyon | sku_bdx)} SKU | Communs : {len(sku_lyon & sku_bdx)} SKU")
print("Uniquement Lyon     :", sorted(sku_lyon - sku_bdx))
print("Uniquement Bordeaux :", sorted(sku_bdx - sku_lyon))
print("Différence symétrique :", sorted(sku_lyon ^ sku_bdx))
```

### Corrigé TP 3.3 : Construire la fiche dictionnaire de l'agence de Lyon

```python
from pathlib import Path

donnees = Path("donnees/velocite_france/referentiel/agences.txt").read_text(encoding="utf-8").splitlines()[1:]
code, ville, responsable, objectif = donnees[2].split(";")

agence_lyon = {
    "code": code,
    "ville": ville,
    "responsable": responsable,
    "objectif_t1_ht": float(objectif),
}
agence_lyon["effectif"] = 8

print(agence_lyon)
print("Téléphone :", agence_lyon.get("telephone", "Non renseigne"))
```

### Corrigé TP 3.4 : Créer un mini-annuaire tarifaire imbriqué

```python
from pathlib import Path

lignes = Path("donnees/velocite_france/referentiel/catalogue.csv").read_text(encoding="utf-8").splitlines()[1:5]

p0 = lignes[0].split(";")
p1 = lignes[1].split(";")
p2 = lignes[2].split(";")
p3 = lignes[3].split(";")

tarifs = {
    p0[0]: {"nom": p0[1], "prix_ht": float(p0[3])},
    p1[0]: {"nom": p1[1], "prix_ht": float(p1[3])},
    p2[0]: {"nom": p2[1], "prix_ht": float(p2[3])},
    p3[0]: {"nom": p3[1], "prix_ht": float(p3[3])},
}

tarifs["VAE-URB-01"]["prix_ht"] = round(tarifs["VAE-URB-01"]["prix_ht"] * 1.05, 2)

print("Nb de VAE chargés :", len(tarifs))
print(f"VAE-URB-01 ({tarifs['VAE-URB-01']['nom']}) : {tarifs['VAE-URB-01']['prix_ht']:.2f} EUR HT")
print("Code VAE-XXX-99 présent :", "VAE-XXX-99" in tarifs)
```

---

## Module 4 : Conditions et contrôle qualité

### Repères d'animation et points de vigilance
- **Piège fréquent 1 :** tester `p.stat().st_size == 0` *avant* `p.exists()` déclenche `FileNotFoundError` sur un fichier inexistant ! Soulignez l'ordre logique des gardes.
- **Piège fréquent 2 :** oublier les parenthèses autour des clauses `and` / `or` au TP 4.3.

### Corrigé TP 4.1 : Contrôler un fichier avant traitement

```python
from pathlib import Path

vrac = Path("donnees/velocite_france/vrac_depot")
# Tester successivement avec chaque nom de fichier :
p = vrac / "FACT_2026-01_nantes_014.txt"  # puis brouillon_test.tmp, FACT_2026-04_paris_099.txt

if not p.exists():
    statut = "INTROUVABLE"
elif p.suffix.lower() == ".tmp":
    statut = "TEMPORAIRE_A_IGNORER"
elif p.stat().st_size == 0:
    statut = "FICHIER_VIDE"
else:
    statut = f"VALIDE ({p.stat().st_size} octets)"

print(f"{p.name} -> {statut}")
```

### Corrigé TP 4.2 : Classer le niveau d'alerte d'une agence

```python
objectif = 38000.00  # tester aussi 32000, 29000, 0
ca = 43754.00        # tester aussi 28090, 18230, 5000

if objectif <= 0:
    statut = "OBJECTIF INVALIDE"
else:
    taux = ca / objectif * 100
    if taux >= 100:
        statut = f"OBJECTIF DEPASSE ({taux:.1f}%)"
    elif taux >= 80:
        statut = f"EN BONNE VOIE ({taux:.1f}%)"
    elif taux >= 60:
        statut = f"SOUS SURVEILLANCE ({taux:.1f}%)"
    else:
        statut = f"ALERTE ({taux:.1f}%)"

print(statut)
```

### Corrigé TP 4.3 : Arbitrer la règle de livraison gratuite

```python
client_pro = False
montant_ht = 1600
zone_corse = True

livraison_gratuite = (client_pro and montant_ht >= 500) or (montant_ht >= 1500 and not zone_corse)
print("Livraison gratuite :", livraison_gratuite)
```

### Corrigé TP 4.4 : Décider du dossier cible dans `vrac_depot/`

```python
from pathlib import Path

p = Path("donnees/velocite_france/vrac_depot/FACT_2026-02_LILLE_021.txt")
nom_min = p.name.lower()

if p.suffix.lower() == ".tmp":
    cible = "A_SUPPRIMER"
elif nom_min.startswith("fact"):
    cible = "factures"
elif nom_min.startswith("devis"):
    cible = "devis"
elif p.suffix.lower() == ".csv":
    cible = "rapports"
else:
    cible = "autres"

print(f"{p.name} -> {cible}")
```

---

## Module 5 : Boucles et parcours de sous-dossiers

### Repères d'animation et points de vigilance
- Moment fort du cours : les étudiants voient Python traverser automatiquement 5 sous-dossiers d'agences (`TP 5.1`), 3 sous-dossiers de logs (`TP 5.2`–`5.3`) et réorganiser un dossier entier (`TP 5.4`).
- **Piège fréquent :** au TP 5.3, un seul `break` dans la boucle interne ne quitte pas la boucle externe sur les fichiers ! Insistez sur la vérification `if trouve: break` (ou `trouve = True`).

### Corrigé TP 5.1 : Inventorier tous les CSV dans `agences/`

```python
from pathlib import Path

agences_dir = Path("donnees/velocite_france/agences")
fichiers_par_agence = {}
lignes_par_agence = {}
total_lignes = 0

for csv_file in sorted(agences_dir.rglob("*.csv")):
    agence = csv_file.parent.name
    nb_lignes = len(csv_file.read_text(encoding="utf-8").splitlines()) - 1
    fichiers_par_agence[agence] = fichiers_par_agence.get(agence, 0) + 1
    lignes_par_agence[agence] = lignes_par_agence.get(agence, 0) + nb_lignes
    total_lignes += nb_lignes

for agence in sorted(fichiers_par_agence):
    print(f"{agence:10s} | {fichiers_par_agence[agence]} fichiers | {lignes_par_agence[agence]} lignes")
print(f"Total réseau : {sum(fichiers_par_agence.values())} fichiers | {total_lignes} lignes")
```

### Corrigé TP 5.2 : Auditer les journaux des bornes de recharge

```python
from pathlib import Path

logs_dir = Path("donnees/velocite_france/logs_bornes")
niveaux = {"INFO": 0, "WARNING": 0, "ERROR": 0, "CRITICAL": 0}
incidents_agence = {}

for log_file in sorted(logs_dir.rglob("*.log")):
    for ligne in log_file.read_text(encoding="utf-8").splitlines():
        morceaux = ligne.split("|")
        agence = morceaux[1].strip()
        niveau = morceaux[2].strip()
        niveaux[niveau] = niveaux.get(niveau, 0) + 1
        if niveau in ("ERROR", "CRITICAL"):
            incidents_agence[agence] = incidents_agence.get(agence, 0) + 1

print("Niveaux :", niveaux)
print("Incidents (ERROR + CRITICAL) par agence :", incidents_agence)
```

### Corrigé TP 5.3 : Localiser la première panne critique (`break` / `continue`)

```python
from pathlib import Path

base = Path("donnees/velocite_france")
trouve = False

for log_file in sorted((base / "logs_bornes").rglob("*.log")):
    lignes = log_file.read_text(encoding="utf-8").splitlines()
    for num, ligne in enumerate(lignes, start=1):
        if "| INFO |" in ligne:
            continue
        if "| CRITICAL |" in ligne:
            print(f"Fichier : {log_file.relative_to(base).as_posix()} (ligne {num})")
            print("Message :", ligne)
            trouve = True
            break
    if trouve:
        break
```

### Corrigé TP 5.4 : Ranger automatiquement `vrac_depot/` dans `exports/depot_trie/`

```python
from pathlib import Path
import shutil

vrac = Path("donnees/velocite_france/vrac_depot")
depot_trie = Path("donnees/velocite_france/exports/depot_trie")
bilan = {"factures": 0, "devis": 0, "rapports": 0, "autres": 0, "ignores_tmp": 0}

for fichier in sorted(vrac.iterdir()):
    if not fichier.is_file():
        continue
    if fichier.suffix.lower() == ".tmp":
        bilan["ignores_tmp"] += 1
        continue

    nom_min = fichier.name.lower()
    if nom_min.startswith("fact"):
        categorie = "factures"
    elif nom_min.startswith("devis"):
        categorie = "devis"
    elif fichier.suffix.lower() == ".csv":
        categorie = "rapports"
    else:
        categorie = "autres"

    dossier_cible = depot_trie / categorie
    dossier_cible.mkdir(parents=True, exist_ok=True)
    shutil.copy2(fichier, dossier_cible / nom_min)
    bilan[categorie] += 1

print("Bilan du rangement :", bilan)
```

---

## Module 6 : Fonctions, gestion d'erreurs et fichiers structurés (`csv`, `zipfile`)

### Repères d'animation et points de vigilance
- Au TP 6.2, faites remarquer que 6 erreurs différentes ont été volontairement glissées dans les 15 CSV : 3 erreurs de conversion (`N/A`, `??`, `erreur` → `ValueError`) et 3 erreurs métier (`quantite = -2`, `quantite = 0`, `prix = -50.00` → garde `qte <= 0 or prix <= 0`). Cela montre que `try / except` ne remplace pas les contrôles métier !
- Au TP 6.3, insistez sur le fait que `retours_2026-02.csv` ne contient que l'en-tête : `csv.DictReader` gère naturellement ce cas avec 0 tour de boucle.

### Corrigé TP 6.1 : Écrire `charger_catalogue(chemin)` avec `csv.DictReader`

```python
import csv
from pathlib import Path


def charger_catalogue(chemin):
    """Charge catalogue.csv dans un dictionnaire indexé par SKU."""
    if not chemin.exists():
        return {}
    catalogue = {}
    with chemin.open(encoding="utf-8", newline="") as f:
        for ligne in csv.DictReader(f, delimiter=";"):
            catalogue[ligne["sku"]] = {
                "nom": ligne["nom"],
                "categorie": ligne["categorie"],
                "prix_ht": float(ligne["prix_ht"]),
                "tva_pct": int(ligne["tva_pct"]),
                "stock_securite": int(ligne["stock_securite"]),
            }
    return catalogue


catalogue = charger_catalogue(Path("donnees/velocite_france/referentiel/catalogue.csv"))
cargo = catalogue["VAE-CARGO-01"]
print("Produits chargés :", len(catalogue))
print(f"VAE-CARGO-01 -> {cargo['nom']} | Catégorie : {cargo['categorie']} | {cargo['prix_ht']:.2f} EUR HT")
```

### Corrigé TP 6.2 : Consolider les 15 CSV d'`agences/` malgré les lignes sales

```python
import csv
from pathlib import Path


def analyser_fichier_ventes(chemin):
    """Analyse un CSV de ventes en filtrant les annulations et les lignes corrompues."""
    ca_ht = 0.0
    nb_valides = 0
    nb_annulees = 0
    nb_erreurs = 0

    with chemin.open(encoding="utf-8", newline="") as f:
        for ligne in csv.DictReader(f, delimiter=";"):
            statut = ligne["statut"].strip().lower()
            if statut != "paye":
                nb_annulees += 1
                continue
            try:
                qte = int(ligne["quantite"].strip())
                prix = float(ligne["prix_unitaire_ht"].strip())
            except ValueError:
                nb_erreurs += 1
                continue
            if qte <= 0 or prix <= 0:
                nb_erreurs += 1
                continue
            ca_ht += qte * prix
            nb_valides += 1

    return {
        "ca_ht": round(ca_ht, 2),
        "nb_valides": nb_valides,
        "nb_annulees": nb_annulees,
        "nb_erreurs": nb_erreurs,
    }


consolide = {}
for csv_file in sorted(Path("donnees/velocite_france/agences").rglob("*.csv")):
    agence = csv_file.parent.name
    res = analyser_fichier_ventes(csv_file)
    if agence not in consolide:
        consolide[agence] = {"ca_ht": 0.0, "nb_valides": 0, "nb_annulees": 0, "nb_erreurs": 0}
    consolide[agence]["ca_ht"] = round(consolide[agence]["ca_ht"] + res["ca_ht"], 2)
    consolide[agence]["nb_valides"] += res["nb_valides"]
    consolide[agence]["nb_annulees"] += res["nb_annulees"]
    consolide[agence]["nb_erreurs"] += res["nb_erreurs"]

for agence, st in sorted(consolide.items()):
    print(f"{agence:10s} | CA: {st['ca_ht']:9.2f} | valides: {st['nb_valides']:2d} | annulees: {st['nb_annulees']} | erreurs: {st['nb_erreurs']}")
```

### Corrigé TP 6.3 : Inspecter, extraire et analyser `retours_sav_t1_2026.zip`

```python
import csv
from pathlib import Path
import zipfile


def analyser_archive_sav(zip_path, dossier_extraction):
    """Extrait l'archive SAV et calcule le bilan des retours valides."""
    with zipfile.ZipFile(zip_path, "r") as zf:
        fichiers_archive = sorted(zf.namelist())
        zf.extractall(dossier_extraction)

    motifs = {}
    cout_total = 0.0
    nb_valides = 0
    nb_erreurs = 0

    for fichier_csv in sorted(dossier_extraction.glob("*.csv")):
        with fichier_csv.open(encoding="utf-8", newline="") as f:
            for ligne in csv.DictReader(f, delimiter=";"):
                try:
                    cout = float(ligne["cout_reparation_ht"].strip())
                except ValueError:
                    nb_erreurs += 1
                    continue
                cout_total += cout
                nb_valides += 1
                motif = ligne["motif"].strip()
                motifs[motif] = motifs.get(motif, 0) + 1

    return fichiers_archive, nb_valides, nb_erreurs, round(cout_total, 2), motifs


base = Path("donnees/velocite_france")
fichiers, valides, erreurs, cout, motifs = analyser_archive_sav(
    base / "imports" / "retours_sav_t1_2026.zip",
    base / "exports" / "sav_extrait",
)
print("Archive :", fichiers)
print(f"Retours valides : {valides} | Lignes corrompues : {erreurs} | Coût total SAV : {cout:.2f} EUR HT")
print("Par motif :", motifs)
```

### Corrigé TP 6.4 : Générer `exports/synthese_agences.csv`

```python
import csv
from pathlib import Path

# Suppose consolide déjà calculé au TP 6.2
base = Path("donnees/velocite_france")
ref_agences = {}
with (base / "referentiel" / "agences.txt").open(encoding="utf-8", newline="") as f:
    for row in csv.DictReader(f, delimiter=";"):
        ref_agences[row["ville"].lower()] = {
            "ville": row["ville"],
            "responsable": row["responsable"],
            "objectif_t1_ht": float(row["objectif_t1_ht"]),
        }

sortie = base / "exports" / "synthese_agences.csv"
with sortie.open("w", encoding="utf-8", newline="") as f:
    ecrivain = csv.writer(f, delimiter=";")
    ecrivain.writerow(["agence", "responsable", "ca_ht", "objectif_t1_ht", "taux_atteinte_pct", "nb_erreurs"])
    for agence in sorted(consolide):
        info = ref_agences[agence]
        ca = consolide[agence]["ca_ht"]
        obj = info["objectif_t1_ht"]
        taux = round(ca / obj * 100, 1)
        ecrivain.writerow([
            info["ville"],
            info["responsable"],
            f"{ca:.2f}",
            f"{obj:.2f}",
            f"{taux:.1f}",
            consolide[agence]["nb_erreurs"],
        ])

print(sortie.read_text(encoding="utf-8"))
```

---

## Module 7 : Compréhensions, tri avancé et audit final

### Repères d'animation et points de vigilance
- Au TP 7.4, encouragez les étudiants à réutiliser les fonctions écrites au Module 6 dans un script autonome (ex. `audit_t1_2026.py`) qu'ils peuvent exécuter en une commande.

### Corrigé TP 7.1 : Filtrer et résumer en 3 compréhensions

```python
from pathlib import Path

base = Path("donnees/velocite_france")
catalogue = charger_catalogue(base / "referentiel" / "catalogue.csv")

gros_txt = sorted([p.name for p in (base / "vrac_depot").glob("*.txt") if p.stat().st_size > 100])
categories = sorted({info["categorie"] for info in catalogue.values()})
nb_csv_par_agence = {
    d.name: len(list(d.glob("*.csv")))
    for d in sorted((base / "agences").iterdir())
    if d.is_dir()
}

print("Fichiers .txt > 100 octets :", len(gros_txt), gros_txt)
print(f"Catégories ({len(categories)}) : {categories}")
print("Exports CSV par agence :", nb_csv_par_agence)
```

### Corrigé TP 7.2 : Classer les agences et le Top 3 des produits

```python
import csv
from pathlib import Path

base = Path("donnees/velocite_france")
catalogue = charger_catalogue(base / "referentiel" / "catalogue.csv")

ca_par_agence = {}
ca_par_sku = {}

for csv_file in sorted((base / "agences").rglob("*.csv")):
    agence = csv_file.parent.name
    with csv_file.open(encoding="utf-8", newline="") as f:
        for ligne in csv.DictReader(f, delimiter=";"):
            if ligne["statut"].strip().lower() != "paye":
                continue
            try:
                qte = int(ligne["quantite"].strip())
                prix = float(ligne["prix_unitaire_ht"].strip())
            except ValueError:
                continue
            if qte <= 0 or prix <= 0:
                continue
            montant = qte * prix
            sku = ligne["sku"].strip()
            ca_par_agence[agence] = round(ca_par_agence.get(agence, 0.0) + montant, 2)
            ca_par_sku[sku] = round(ca_par_sku.get(sku, 0.0) + montant, 2)

classement_agences = sorted(ca_par_agence.items(), key=lambda item: (-item[1], item[0]))
top3_sku = sorted(ca_par_sku.items(), key=lambda item: (-item[1], item[0]))[:3]

print("Classement agences :", classement_agences)
for rang, (sku, ca) in enumerate(top3_sku, start=1):
    print(f"Top {rang} : {sku} ({catalogue[sku]['nom']}) — {ca:.2f} EUR")
```

### Corrigé TP 7.3 : Contrôles qualité globaux avec `any()` et `all()`

```python
toutes_3_csv = all(nb >= 3 for nb in nb_csv_par_agence.values())
au_moins_un_100 = any(
    ca_par_agence[ag] >= ref_agences[ag]["objectif_t1_ht"]
    for ag in ca_par_agence
)
skus_non_vendus = sorted(set(catalogue.keys()) - set(ca_par_sku.keys()))
existe_non_vendu = any(sku not in ca_par_sku for sku in catalogue)

print("Toutes les agences ont >= 3 CSV :", toutes_3_csv)
print("Au moins une agence >= 100% obj :", au_moins_un_100)
print(f"Existe un SKU jamais vendu      : {existe_non_vendu} -> {skus_non_vendus}")
```

### Corrigé TP 7.4 (Synthèse) : Générer `exports/rapport_audit_t1_2026.txt`

```python
import csv
from pathlib import Path
import zipfile

base = Path("donnees/velocite_france")

# 1. Référentiels
catalogue = {}
with (base / "referentiel" / "catalogue.csv").open(encoding="utf-8", newline="") as f:
    for row in csv.DictReader(f, delimiter=";"):
        catalogue[row["sku"]] = row["nom"]

objectifs = {}
with (base / "referentiel" / "agences.txt").open(encoding="utf-8", newline="") as f:
    for row in csv.DictReader(f, delimiter=";"):
        objectifs[row["ville"].lower()] = (row["ville"], float(row["objectif_t1_ht"]))

# 2. Ventes des 15 CSV
ca_agence = {}
ca_sku = {}
nb_erreurs_ventes = 0

for csv_file in sorted((base / "agences").rglob("*.csv")):
    ag = csv_file.parent.name
    with csv_file.open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f, delimiter=";"):
            if row["statut"].strip().lower() != "paye":
                continue
            try:
                qte = int(row["quantite"].strip())
                prix = float(row["prix_unitaire_ht"].strip())
            except ValueError:
                nb_erreurs_ventes += 1
                continue
            if qte <= 0 or prix <= 0:
                nb_erreurs_ventes += 1
                continue
            montant = qte * prix
            sku = row["sku"].strip()
            ca_agence[ag] = round(ca_agence.get(ag, 0.0) + montant, 2)
            ca_sku[sku] = round(ca_sku.get(sku, 0.0) + montant, 2)

ca_total = round(sum(ca_agence.values()), 2)
meilleure_ca = max(ca_agence.items(), key=lambda item: item[1])
meilleure_taux = max(
    ((ag, round(ca / objectifs[ag][1] * 100, 1)) for ag, ca in ca_agence.items()),
    key=lambda item: item[1],
)
skus_non_vendus = sorted(set(catalogue) - set(ca_sku))

# 3. Logistique
exp = set((base / "logistique" / "expeditions_t1.txt").read_text(encoding="utf-8").splitlines())
fac = set((base / "logistique" / "factures_t1.txt").read_text(encoding="utf-8").splitlines())
exp_non_fac = sorted(exp - fac)
fac_non_exp = sorted(fac - exp)

# 4. Bornes de recharge
nb_incidents = 0
premiere_critique = ""
for log_file in sorted((base / "logs_bornes").rglob("*.log")):
    for ligne in log_file.read_text(encoding="utf-8").splitlines():
        niveau = ligne.split("|")[2].strip()
        if niveau in ("ERROR", "CRITICAL"):
            nb_incidents += 1
        if niveau == "CRITICAL" and not premiere_critique:
            premiere_critique = ligne

# 5. Archive SAV ZIP
sav_dir = base / "exports" / "sav_extrait"
with zipfile.ZipFile(base / "imports" / "retours_sav_t1_2026.zip", "r") as zf:
    zf.extractall(sav_dir)

nb_sav_valides = 0
nb_sav_erreurs = 0
cout_sav = 0.0
for f_csv in sorted(sav_dir.glob("*.csv")):
    with f_csv.open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f, delimiter=";"):
            try:
                cout_sav += float(row["cout_reparation_ht"].strip())
                nb_sav_valides += 1
            except ValueError:
                nb_sav_erreurs += 1

# 6. Écriture du rapport final
rapport = "\n".join([
    "============================================================",
    "RAPPORT D'AUDIT T1 2026 — VELOCITE FRANCE",
    "============================================================",
    f"CA HT consolide reseau      : {ca_total:.2f} EUR",
    f"Meilleure agence (CA HT)    : {objectifs[meilleure_ca[0]][0]} ({meilleure_ca[1]:.2f} EUR)",
    f"Meilleure agence (objectif) : {objectifs[meilleure_taux[0]][0]} ({meilleure_taux[1]:.1f}%)",
    f"Lignes de ventes corrompues : {nb_erreurs_ventes}",
    f"SKU jamais vendus           : {', '.join(skus_non_vendus)}",
    "------------------------------------------------------------",
    f"Expediees non facturees ({len(exp_non_fac)}) : {', '.join(exp_non_fac)}",
    f"Facturees non expediees ({len(fac_non_exp)}) : {', '.join(fac_non_exp)}",
    "------------------------------------------------------------",
    f"Incidents bornes (ERR+CRIT) : {nb_incidents}",
    f"1re panne critique          : {premiere_critique}",
    "------------------------------------------------------------",
    f"Retours SAV valides (ZIP)   : {nb_sav_valides} (cout HT : {cout_sav:.2f} EUR, erreurs : {nb_sav_erreurs})",
    "",
])

rapport_path = base / "exports" / "rapport_audit_t1_2026.txt"
rapport_path.write_text(rapport, encoding="utf-8")
print(rapport)
```
