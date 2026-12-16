# Mémento Python : référence des fondamentaux

Ce document rassemble l'ensemble des notions abordées de `TP0` à `TP8`. Il sert de référence rapide pour la suite du cursus.

## 1. Commentaires et affichage (`TP0`)

```python
# Commentaire ignoré par Python lors de l'exécution
print("Bonjour Python !")
```

Un bon commentaire explique **pourquoi** un choix est fait plutôt que ce que le code dit déjà. Dans Jupyter, la dernière expression d'une cellule s'affiche automatiquement sans `print()`.

## 2. Variables et types de base (`TP1`)

```python
pays = "Japon"          # str (chaîne de caractères)
population = 125000000  # int (entier)
inflation = 2.4         # float (nombre décimal)
membre_g7 = True        # bool (True ou False)
remarque = None         # NoneType (absence de valeur)

type(inflation)         # <class 'float'>
```

Les noms de variables s'écrivent en `snake_case` (minuscules séparées par `_`), sans espace ni chiffre au début.

## 3. Opérations numériques (`TP1`)

| Opérateur | Rôle | Exemple | Résultat |
| :---: | :--- | :--- | :--- |
| `+` `-` `*` | Addition, soustraction, multiplication | `12 * 4` | `48` |
| `/` | Division décimale (renvoie toujours un `float`) | `7 / 2` | `3.5` |
| `//` | Division entière (quotient) | `7 // 2` | `3` |
| `%` | Modulo (reste de la division) | `7 % 2` | `1` |
| `**` | Puissance | `2 ** 5` | `32` |

Fonctions utiles : `round(3.14159, 2)`, `abs(-5)`, `int("42")`, `float("3.5")`.

## 4. Chaînes de caractères (`str`) (`TP1`)

```python
titre = "  <h1>PIB mondial</h1>  "
len(titre)                       # Longueur
titre.strip()                    # Supprime les espaces aux extrémités
titre.upper() / titre.lower()    # Majuscules / minuscules
titre.replace("<h1>", "")        # Remplace un texte par un autre
"Paris,Tokyo,Lima".split(",")    # Découpe en liste
", ".join(["Paris", "Tokyo"])    # Assemble une liste en chaîne

# Indexation et tranches (slicing) : texte[debut:fin:pas]
mot = "Python"
mot[0]     # 'P'
mot[-1]    # 'n'
mot[0:3]   # 'Pyt' (fin exclue)
mot[::-1]  # 'nohtyP' (chaîne inversée)

# Formatage avec f-string
taux = 3.456
f"Croissance : {taux:.1f} %"     # "Croissance : 3.5 %"
```

## 5. Listes (`list`) (`TP2`)

Collection ordonnée et modifiable (*mutable*), autorisant les doublons.

```python
notes = [12, 15, 9, 18]

notes[0]                 # Premier élément -> 12
notes[-1]                # Dernier élément -> 18
notes[1:3]               # Tranche -> [15, 9]
notes[2] = 11            # Modification par index

notes.append(16)         # Ajoute à la fin
notes.insert(0, 14)      # Insère à un index précis
notes.extend([10, 17])   # Ajoute plusieurs éléments
notes.remove(15)         # Retire la première occurrence par valeur
dernier = notes.pop()    # Retire et renvoie le dernier élément (ou à un index)

notes.sort()             # Trie la liste en place
triee = sorted(notes)    # Renvoie une nouvelle liste triée
copie = notes.copy()     # Crée une copie indépendante
```

Fonctions utiles sur des listes numériques : `len(x)`, `min(x)`, `max(x)`, `sum(x)`.

## 6. Tuples (`tuple`) (`TP2`)

Collection ordonnée et non modifiable (*immutable*), adaptée aux données fixes.

```python
coordonnees = (48.8566, 2.3522)
capitales_info = ("France", "Paris", 68)
singleton = (42,)        # Virgule obligatoire pour un seul élément

# Déballage (unpacking)
pays, capitale, millions_hab = capitales_info
```

## 7. Ensembles (`set`) (`TP3`)

Collection non ordonnée, modifiable et sans doublons.

```python
langues = {"français", "anglais", "français"}  # {"français", "anglais"}
vide = set()                                   # {} crée un dictionnaire vide

langues.add("espagnol")
langues.discard("italien")  # Ne lève pas d'erreur si absent
"anglais" in langues        # True
```

Opérations ensemblistes :

| Opération | Syntaxe | Méthode | Sens |
| :--- | :---: | :--- | :--- |
| Union | `a \| b` | `a.union(b)` | Tous les éléments de `a` ou `b` |
| Intersection | `a & b` | `a.intersection(b)` | Éléments communs à `a` et `b` |
| Différence | `a - b` | `a.difference(b)` | Dans `a` mais pas dans `b` |
| Différence symétrique | `a ^ b` | `a.symmetric_difference(b)` | Dans `a` ou `b`, mais pas les deux |
| Inclusion | `a <= b` | `a.issubset(b)` | Tous les éléments de `a` sont dans `b` |

## 8. Comparatif des collections (`TP3` et `TP4`)

| Type | Syntaxe | Ordonné | Modifiable | Doublons | Usage principal |
| :--- | :--- | :---: | :---: | :---: | :--- |
| `list` | `[1, 2]` | Oui | Oui | Oui | Série ordonnée qui évolue |
| `tuple` | `(1, 2)` | Oui | Non | Oui | Enregistrement fixe ou coordonnées |
| `set` | `{1, 2}` | Non | Oui | Non | Unicité, dédoublonnage, comparaisons d'ensembles |
| `dict` | `{"a": 1}` | Oui* | Oui | Clés uniques | Associer des clés uniques à des valeurs |

*\* Les dictionnaires conservent l'ordre d'insertion depuis Python 3.7.*

## 9. Dictionnaires (`dict`) (`TP4`)

Collection de paires `clé : valeur`.

```python
pays = {"nom": "Brésil", "capitale": "Brasilia", "population": 203}

pays["nom"]                     # Accès direct (KeyError si absente)
pays.get("monnaie", "Inconnue") # Accès sécurisé avec valeur par défaut
pays["population"] = 204        # Modification
pays["monnaie"] = "Real"        # Ajout
pays.pop("capitale")            # Suppression avec retour de la valeur

"nom" in pays                   # Teste la présence d'une clé
pays.keys()                     # Vue des clés (supporte &, -, |)
pays.values()                   # Vue des valeurs
pays.items()                    # Vue des paires (clé, valeur)

fusion = pays | {"continent": "Amérique du Sud"}
```

## 10. Logique conditionnelle et Guard Clauses (`TP5`)

Opérateurs de comparaison : `==`, `!=`, `<`, `<=`, `>`, `>=`, `in`, `not in`, `is None`.
Opérateurs logiques : `and`, `or`, `not`.

```python
if pib_par_hab >= 40000:
    categorie = "Élevé"
elif pib_par_hab >= 15000:
    categorie = "Intermédiaire"
else:
    categorie = "Modéré"
```

Une **guard clause** vérifie et écarte les cas invalides en premier afin de garder le code plat et lisible :

```python
def taux_variation(ancien, nouveau):
    if ancien <= 0:
        return None
    return round(((nouveau - ancien) / ancien) * 100, 2)
```

Valeurs évaluées comme fausses (*falsy*) : `False`, `None`, `0`, `0.0`, `""`, `[]`, `()`, `{}`, `set()`.

## 11. `range()` et boucles `for` / `while` (`TP6`)

```python
range(5)          # 0, 1, 2, 3, 4
range(1, 6)       # 1, 2, 3, 4, 5
range(0, 10, 2)   # 0, 2, 4, 6, 8
range(5, 0, -1)   # 5, 4, 3, 2, 1

for ville in ["Rome", "Athènes", "Le Caire"]:
    print(ville)

for rang, ville in enumerate(["Rome", "Athènes"], start=1):
    print(rang, ville)

for cle, valeur in pays.items():
    print(cle, valeur)

capital = 1000
while capital < 1500:
    capital *= 1.05
```

Dans une boucle, `continue` passe immédiatement au tour suivant et `break` interrompt la boucle.

## 12. Fonctions et Docstrings (`TP7`)

```python
def interets_composes(capital, taux, annees=1):
    """Calcule le capital final avec intérêts composés.

    Paramètres :
        capital (float) : somme initiale investie (> 0).
        taux (float) : taux annuel en décimal (ex. 0.05 pour 5 %).
        annees (int) : durée de placement en années.

    Retourne :
        float | None : montant final arrondi à 2 décimales, ou None si invalide.
    """
    if capital <= 0 or annees < 0:
        return None
    return round(capital * ((1 + taux) ** annees), 2)

help(interets_composes)
```

`return` renvoie une valeur exploitable par la suite du programme, tandis que `print()` affiche simplement du texte et renvoie `None`. Les variables définies dans une fonction sont locales.

## 13. Compréhensions (`TP8`)

```python
prix = [12.5, 48.0, 9.9, 120.0, 48.0]

# List comprehension
chers = [p for p in prix if p >= 40]
avec_tva = [round(p * 1.2, 2) for p in prix]

# Set comprehension
uniques_chers = {p for p in prix if p >= 40}

# Dict comprehension
taux_change = {"USD": 1.08, "GBP": 0.85, "JPY": 162.5}
fortes = {devise: t for devise, t in taux_change.items() if t >= 1}
```

Si une compréhension devient difficile à lire rapidement, une boucle `for` classique reste préférable.

## 14. Erreurs courantes

| Erreur | Cause fréquente |
| :--- | :--- |
| `SyntaxError` | Parenthèse ou guillemet non fermé, `:` oublié après `if`, `for` ou `def` |
| `IndentationError` | Décalage d'espaces incohérent dans un bloc |
| `NameError` | Variable ou fonction non définie ou mal orthographiée |
| `TypeError` | Opération entre types incompatibles ou modification d'un `tuple` |
| `IndexError` | Index hors limites dans une liste ou une chaîne |
| `KeyError` | Clé absente dans un dictionnaire |
| `ZeroDivisionError` | Division par zéro |
