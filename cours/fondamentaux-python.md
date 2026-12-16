---
marp: true
theme: default
size: 16:9
paginate: true
style: |
  section {
    background-color: #f8fafc;
    color: #17233a;
    font-family: Arial, sans-serif;
    font-size: 30px;
    line-height: 1.25;
    padding: 38px 55px;
  }
  h1, h2 { color: #12355b; }
  h1 { font-size: 1.7em; }
  h2 { font-size: 1.3em; }
  strong { color: #075985; }
  code { font-size: 0.9em; }
  pre {
    background-color: #e8eef5;
    border-radius: 10px;
    padding: 14px 22px;
  }
  section::after { color: #52657a; font-size: 0.55em; }
---

# Les fondamentaux de Python

## Comprendre pour pratiquer

Un parcours de cours pour accompagner les **TP0 à TP8**

---

## Notre parcours

1. Exécuter du code, manipuler des valeurs et du texte
2. Organiser les données en collections
3. Prendre des décisions et répéter des actions
4. Construire des fonctions et des compréhensions

Pour chaque notion : comprendre l'idée, lire l'exemple, puis essayer dans le TP correspondant.

---

## TP0 · Un notebook, c'est quoi ?

Un notebook Jupyter réunit du texte et des **cellules de code**.

- Exécuter la cellule sélectionnée avec **Maj + Entrée**.
- Les variables restent en mémoire entre les cellules.
- L'ordre d'exécution compte : une cellule peut dépendre d'une autre.
- En cas de doute, redémarrer le noyau et réexécuter les cellules dans l'ordre.

---

## Afficher et commenter

```python
nom = "Python"
print("Bonjour", nom)
print(2 + 3)
```

Affiche `Bonjour Python`, puis `5`. `print()` sert à afficher.

Un commentaire commence par `#` : Python l'ignore. Il est utile pour expliquer **pourquoi** une étape est nécessaire.

---

## Lire une erreur

```python
prix = 10
print(prxi)
```

`NameError` indique ici que le nom `prxi` n'est pas défini.

1. Lire le type et le message de l'erreur.
2. Repérer la ligne indiquée et les cellules dont elle dépend.
3. Corriger, réexécuter et vérifier le résultat.

Une erreur de syntaxe empêche la lecture du code ; une erreur logique peut produire un résultat faux sans message.

---

## TP1 · Variables et valeurs

Une variable associe un **nom** à une valeur ; `=` réalise une affectation.

```python
ville = "Paris"       # str : texte
habitants = 2_100_000 # int : entier
temperature = 18.5    # float : nombre décimal
ouverte = True        # bool : vrai ou faux
```

`type(ville)` permet d'inspecter le type. Utiliser des noms explicites en `snake_case` et un point pour les décimales.

---

## Une affectation n'est pas une égalité

```python
quantite = 3
quantite = quantite + 2
print(quantite)  # 5
```

Python calcule d'abord la partie droite, puis associe le résultat au nom à gauche.

`=` affecte une valeur ; `==` compare deux valeurs.

---

## Calculer avec des nombres

| Expression | Résultat | Signification |
| :--- | :---: | :--- |
| `7 + 2`, `7 - 2`, `7 * 2` | `9`, `5`, `14` | Opérations usuelles |
| `7 / 2` | `3.5` | Division |
| `7 // 2`, `7 % 2` | `3`, `1` | Quotient entier et reste |
| `2 ** 3` | `8` | Puissance |

Les parenthèses précisent l'ordre : `(2 + 3) * 4` vaut `20`.

---

## Calculer un pourcentage

```python
capacite = 500
utilise = 125
pourcentage = utilise / capacite * 100
print(pourcentage)  # 25.0
```

La fraction utilisée est `utilise / capacite`, puis on multiplie par 100.

**Attention :** la division par zéro provoque une erreur. Identifier les valeurs autorisées avant de calculer.

---

## Chaînes de caractères

Une chaîne (`str`) représente du texte entre guillemets.

```python
message = "  Bonjour Python  "
print(message.strip())          # Bonjour Python
print(message.lower().strip())  # bonjour python
print(len("Python"))            # 6
```

Les méthodes comme `strip()` et `lower()` renvoient une **nouvelle** chaîne ; elles ne modifient pas la chaîne d'origine.

---

## Accéder au texte et le formater

```python
mot = "Python"
print(mot[0])       # P
print(mot[-1])      # n
print(mot[1:4])     # yth
```

Les indices commencent à **0** ; dans une tranche `[début:fin]`, la fin est exclue.

```python
note = 15.5
print(f"Note : {note:.1f} / 20")  # Note : 15.5 / 20
```

Une **f-string** insère des valeurs dans du texte.

---

## Découper et assembler du texte

```python
texte = "Paris,Lima,Tokyo"
villes = texte.split(",")
print(villes)                # ['Paris', 'Lima', 'Tokyo']
print(" / ".join(villes))    # Paris / Lima / Tokyo
```

`split()` crée une liste ; `join()` assemble des chaînes avec un séparateur.

---

## TP2 · Les listes

Une liste rassemble des éléments **ordonnés et modifiables** ; les doublons sont autorisés.

```python
notes = [12, 15, 9]
print(notes[0])   # 12
print(notes[1:])  # [15, 9]
notes[2] = 10
notes.append(18)
print(notes)      # [12, 15, 10, 18]
```

Un indice inexistant provoque une `IndexError`.

---

## Modifier et trier une liste

```python
notes = [12, 15, 9]
notes.remove(15)       # retire la première valeur 15
notes.append(18)
triees = sorted(notes) # nouvelle liste : [9, 12, 18]
notes.sort()           # trie notes sur place
```

`len(notes)` compte les éléments ; `sum(notes)`, `min(notes)` et `max(notes)` résument une liste numérique non vide pour `min` et `max`.

---

## Référence ou copie ?

```python
notes = [12, 15]
alias = notes
copie = notes.copy()
alias.append(18)
print(notes)  # [12, 15, 18]
print(copie)  # [12, 15]
```

`alias` et `notes` désignent la même liste. `copy()` crée une **copie superficielle** : les éventuels éléments mutables imbriqués restent partagés.

---

## Les tuples

Un tuple est ordonné, mais ses éléments ne peuvent pas être remplacés après sa création.

```python
position = (48.86, 2.35)
latitude, longitude = position
print(latitude)   # 48.86
```

Le **déballage** associe chaque valeur à un nom. Un tuple à un élément s'écrit `(42,)`.

À utiliser notamment pour regrouper des valeurs que l'on ne souhaite pas réaffecter individuellement.

---

## TP3 · Les ensembles

Un `set` contient des éléments **uniques**, sans ordre garanti.

```python
langues = {"français", "anglais", "français"}
print(len(langues))           # 2
langues.add("espagnol")
print("anglais" in langues)   # True
```

Pour créer un ensemble vide, utiliser `set()` : `{}` crée un dictionnaire vide. Un ensemble ne s'indexe pas.

---

## Comparer des ensembles

```python
a = {"Python", "SQL"}
b = {"SQL", "Java"}
print(a & b)  # {'SQL'} : intersection
```

- `a | b` : union, tous les éléments des deux ensembles.
- `a & b` : intersection, éléments communs.
- `a - b` : éléments de `a` absents de `b`.
- `a <= b` : tous les éléments de `a` sont dans `b`.

L'ordre d'affichage d'un ensemble peut varier.

---

## Choisir une collection

| Type | Ordre | Modifiable ? | Utilisation |
| :--- | :--- | :---: | :--- |
| `list` | Oui | Oui | Suite d'éléments, doublons possibles |
| `tuple` | Oui | Non | Regroupement de valeurs fixes |
| `set` | Non garanti | Oui | Valeurs uniques, comparaison |
| `dict` | Insertion | Oui | Association clé → valeur |

Le bon choix dépend de ce que l'on souhaite faire, pas seulement de la syntaxe.

---

## TP4 · Les dictionnaires

Un dictionnaire associe des **clés uniques** à des valeurs.

```python
pays = {"nom": "Japon", "capitale": "Tokyo"}
print(pays["nom"])                  # Japon
pays["population"] = 125           # ajout
pays["capitale"] = "Tokyo"          # modification
print(pays.get("monnaie", "inconnue"))
```

`pays["clé"]` lève une `KeyError` si la clé manque ; `get()` renvoie la valeur par défaut indiquée.

---

## Parcourir et imbriquer

```python
pays = {"nom": "Japon", "villes": ["Tokyo", "Osaka"]}
print(pays["villes"][0])  # Tokyo

for cle, valeur in pays.items():
    print(cle, valeur)
```

`keys()` donne une vue des clés, `values()` des valeurs et `items()` des couples clé-valeur.

`"nom" in pays` vérifie la présence d'une **clé**.

---

## TP5 · Comparer et combiner

Une comparaison produit un booléen : `True` ou `False`.

```python
age = 18
print(age >= 18)                   # True
print(age == 20)                   # False
print(age >= 18 and age < 25)      # True
```

Comparaisons : `==`, `!=`, `<`, `<=`, `>`, `>=`, `in`.

Logique : `and` exige les deux conditions, `or` au moins une ; `not` inverse le résultat.

---

## Choisir avec if / elif / else

```python
note = 14
if note >= 16:
    mention = "Très bien"
elif note >= 10:
    mention = "Admis"
else:
    mention = "À revoir"
print(mention)  # Admis
```

Les conditions sont examinées dans l'ordre. Le `:` et l'**indentation** délimitent les blocs : utiliser quatre espaces.

---

## Valeurs vraies et fausses

Dans une condition, certaines valeurs sont considérées comme fausses : `0`, `""`, `[]`, `{}`, `set()` et `None`.

```python
notes = []
if not notes:
    print("Aucune note")
```

`None` représente l'absence de valeur. Pour le tester explicitement, écrire `valeur is None`.

---

## Écarter un cas invalide

Une **clause de garde** traite d'abord un cas qui empêche le calcul ; la suite reste plus facile à lire.

```python
capacite = 0
utilise = 125
if capacite <= 0:
    print("Capacité invalide")
else:
    print(utilise / capacite * 100)
```

Dans une fonction, une garde peut aussi terminer immédiatement avec `return` : nous y reviendrons au TP7.

---

## TP6 · Répéter avec for

```python
villes = ["Paris", "Lima", "Tokyo"]
for ville in villes:
    print(ville)
```

À chaque tour, `ville` prend la valeur d'un élément de la liste.

Utiliser `for` pour parcourir les éléments d'une collection ou une séquence de nombres.

---

## Générer des nombres avec range

```python
for nombre in range(1, 6, 2):
    print(nombre)  # 1, puis 3, puis 5
```

`range(début, fin, pas)` produit une séquence : **fin exclue**.

- `range(4)` : 0, 1, 2, 3
- `range(2, 5)` : 2, 3, 4
- `range(5, 0, -1)` : 5, 4, 3, 2, 1

---

## Accumuler un résultat

```python
notes = [12, 15, 9]
total = 0
for note in notes:
    total = total + note
print(total)              # 36
print(total / len(notes)) # 12.0
```

On initialise l'accumulateur avant la boucle. Pour calculer une moyenne, vérifier que la liste n'est pas vide avant de diviser.

---

## Répéter avec while

```python
compteur = 1
while compteur <= 3:
    print(compteur)
    compteur += 1
```

La boucle continue **tant que** la condition est vraie. Ici, elle affiche 1, 2, puis 3.

La condition doit finir par devenir fausse : sinon la boucle peut ne jamais se terminer.

---

## Contrôler une boucle

```python
for nombre in range(1, 6):
    if nombre == 2:
        continue
    if nombre == 5:
        break
    print(nombre)  # 1, puis 3, puis 4
```

`continue` passe au tour suivant ; `break` quitte immédiatement la boucle.

---

## TP7 · Créer une fonction

Une fonction nomme un traitement réutilisable.

```python
def saluer(nom):
    return f"Bonjour {nom}"

message = saluer("Lima")
print(message)  # Bonjour Lima
```

`nom` est un **paramètre** ; `"Lima"` est un **argument** fourni lors de l'appel.

---

## Retourner ou afficher ?

```python
def doubler(nombre):
    return nombre * 2

resultat = doubler(4)
print(resultat + 1)  # 9
```

`return` termine la fonction et transmet une valeur à l'appelant. `print()` affiche seulement.

Sans `return` explicite, une fonction renvoie `None`.

---

## Paramètres et valeurs par défaut

```python
def prix_total(prix, quantite=1):
    return prix * quantite

print(prix_total(4))                # 4
print(prix_total(4, 3))             # 12
print(prix_total(quantite=2, prix=4))  # 8
```

Un argument peut être positionnel ou nommé. La valeur par défaut s'applique si l'argument correspondant est omis.

---

## Clause de garde dans une fonction

```python
def moyenne(notes):
    """Renvoie la moyenne, ou None si la liste est vide."""
    if not notes:
        return None
    return sum(notes) / len(notes)

print(moyenne([12, 15, 9]))  # 12.0
print(moyenne([]))            # None
```

Le premier `return` évite une division par zéro. L'appelant doit prendre en compte le cas `None`.

---

## Documenter et tester

La **docstring**, placée au début d'une fonction, décrit son rôle, ses paramètres et son résultat, y compris les cas particuliers.

Pour tester `moyenne` :

| Entrée | Résultat attendu | Pourquoi ? |
| :--- | :--- | :--- |
| `[12, 15, 9]` | `12.0` | Cas courant |
| `[0]` | `0.0` | Valeur limite |
| `[]` | `None` | Liste vide |

---

## TP8 · Compréhensions de liste

Une compréhension construit une collection à partir d'une boucle.

```python
nombres = [1, 2, 3, 4]
carres = [nombre ** 2 for nombre in nombres]
print(carres)  # [1, 4, 9, 16]
```

Lire : « calculer `nombre ** 2` pour chaque `nombre` de `nombres` ».

---

## Transformer et filtrer

```python
nombres = [1, 2, 3, 4]
pairs_doubles = [n * 2 for n in nombres if n % 2 == 0]
print(pairs_doubles)  # [4, 8]
```

Le `if` final **filtre** les éléments avant la transformation.

Une boucle classique reste préférable si la compréhension devient difficile à lire.

---

## Ensembles et dictionnaires en compréhension

```python
mots = ["chat", "chien", "chat"]
longueurs = {len(mot) for mot in mots}
par_mot = {mot: len(mot) for mot in mots}
print(longueurs == {4, 5})  # True
print(par_mot)  # {'chat': 4, 'chien': 5}
```

L'ensemble élimine les doublons ; dans le dictionnaire, une clé répétée conserve la dernière valeur associée.

---

## À vous de jouer

On dispose de `notes = [8, 12, 15, 9]`.

1. Construire la liste des notes supérieures ou égales à 10.
2. Écrire une fonction qui renvoie leur moyenne, ou `None` si aucune ne convient.
3. Vérifier le résultat pour cette liste et pour `[8, 9]`.

Réfléchir aux entrées, aux sorties et au cas limite avant de coder.

---

## Une solution possible

```python
def moyenne_admises(notes):
    """Renvoie la moyenne des notes >= 10, ou None."""
    admises = [note for note in notes if note >= 10]
    if not admises:
        return None
    return sum(admises) / len(admises)

print(moyenne_admises([8, 12, 15, 9]))  # 13.5
print(moyenne_admises([8, 9]))           # None
```

---

## À retenir

- **Données** : choisir le bon type et la bonne collection.
- **Logique** : comparer, décider, répéter.
- **Organisation** : découper en fonctions et documenter.
- **Démarche** : prévoir le résultat, coder, tester les cas limites.

Poursuivre avec les **TP0 à TP8** et consulter le **Mémento Python** comme référence.
