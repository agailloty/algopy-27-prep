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
    font-size: 28px;
    line-height: 1.3;
    padding: 38px 55px;
  }
  h1, h2 { color: #12355b; }
  h1 { font-size: 1.65em; }
  h2 { font-size: 1.25em; }
  strong { color: #075985; }
  code { font-size: 0.88em; }
  pre {
    background: #e8eef5;
    border-radius: 10px;
    padding: 18px 20px;
  }
  section.split {
    display: grid;
    grid-template-columns: 1fr 1fr;
    grid-template-rows: auto 1fr;
    column-gap: 36px;
    align-items: center;
  }
  section.split h2 {
    grid-column: 1 / -1;
    align-self: end;
  }
  section.split > div, section.split > pre {
    min-width: 0;
  }
  section.split > pre {
    margin: 0;
    font-size: 0.88em;
  }
  section::after { color: #52657a; font-size: 0.55em; }
---

# Comprendre Python

## Des instructions aux objets

Fil conducteur : construire progressivement un petit programme qui suit des **températures**.

---

<!-- _class: split -->

## Une instruction : demander une action

<div>

Un programme est une suite d'**instructions** que Python exécute.

Ici, `print()` demande d'afficher une valeur.

Python exécute les instructions dans l'ordre : le titre apparaît avant la température.

</div>

```python
print("Station de Paris")
print(19.5)

# Affichage :
# Station de Paris
# 19.5
```

---

<!-- _class: split -->

## Nommer une donnée

<div>

Une variable donne un **nom** à une valeur pour pouvoir la réutiliser.

`=` est une affectation : il associe au nom situé à gauche la valeur calculée à droite.

Les commentaires après `#` ne sont pas exécutés.

</div>

```python
temperature = 19.5
print(temperature)  # 19.5

temperature = 20.0
print(temperature)  # 20.0
```

---

<!-- _class: split -->

## Un bloc : regrouper des instructions

<div>

Un **bloc de code** regroupe des instructions qui vont ensemble.

Après `:`, elles sont décalées vers la droite : c'est l'**indentation**. En Python, elle délimite le bloc.

La convention est d'utiliser **quatre espaces**.

</div>

```python
if True:
    print("Station de Paris")
    print("Mesure disponible")

print("Fin")
```

---

<!-- _class: split -->

## Contrôler ce qui s'exécute

<div>

Une **condition** permet d'exécuter un bloc seulement si une affirmation est vraie.

Ici, on affiche une alerte si la température dépasse 30 °C.

`>` compare deux valeurs ; le résultat est vrai ou faux.

</div>

```python
temperature = 32

if temperature > 30:
    print("Alerte chaleur")

print("Contrôle terminé")
```

---

<!-- _class: split -->

## Choisir entre plusieurs blocs

<div>

`if` vérifie la première condition, `elif` une autre, et `else` traite les cas restants.

Un seul de ces blocs est exécuté. L'ordre des tests est donc important.

</div>

```python
temperature = 20

if temperature > 30:
    print("Chaud")
elif temperature >= 15:
    print("Doux")
else:
    print("Frais")
# Affiche : Doux
```

---

<!-- _class: split -->

## Répéter un bloc avec for

<div>

Une **boucle** évite de réécrire plusieurs fois les mêmes instructions.

À chaque tour, `jour` prend une valeur produite par `range`.

`range(1, 4)` va de 1 à 3 : la borne de fin est exclue.

</div>

```python
for jour in range(1, 4):
    print("Jour", jour)

# Jour 1
# Jour 2
# Jour 3
```

---

<!-- _class: split -->

## Répéter tant qu'une condition est vraie

<div>

`while` exécute son bloc **tant que** la condition est vraie.

Ici, on augmente le numéro du jour à chaque tour.

Il faut prévoir ce qui fera devenir la condition fausse, sinon la boucle peut ne jamais s'arrêter.

</div>

```python
jour = 1
while jour <= 3:
    print("Jour", jour)
    jour = jour + 1

# Affiche les jours 1 à 3
```

---

<!-- _class: split -->

## Réutiliser un bloc : une fonction

<div>

Une **fonction** regroupe des instructions sous un nom.

`def` définit la fonction. Son bloc ne s'exécute pas à la définition : on l'exécute en l'**appelant**.

On peut appeler ce même bloc plusieurs fois.

</div>

```python
def afficher_station():
    print("Station de Paris")
    print("Relevé météo")

afficher_station()
afficher_station()
```

---

<!-- _class: split -->

## Des paramètres pour varier

<div>

Un **paramètre** est un nom prévu dans la définition de la fonction.

À chaque appel, on lui fournit un **argument** : le même traitement fonctionne alors avec des données différentes.

</div>

```python
def afficher_station(ville):
    print("Station de", ville)

afficher_station("Paris")
afficher_station("Lyon")

# Station de Paris
# Station de Lyon
```

---

<!-- _class: split -->

## Plusieurs paramètres

<div>

Une fonction peut recevoir plusieurs données.

Ici, les arguments sont transmis dans le même ordre que les paramètres : d'abord la ville, puis la mesure.

</div>

```python
def afficher_mesure(ville, mesure):
    print(ville, ":", mesure, "°C")

afficher_mesure("Paris", 19.5)
afficher_mesure("Lyon", 22.0)

# Paris : 19.5 °C
# Lyon : 22.0 °C
```

---

<!-- _class: split -->

## Retourner une valeur

<div>

`return` termine la fonction et transmet un résultat à l'appelant.

On peut ensuite enregistrer ce résultat, le comparer ou l'utiliser dans un calcul.

`print()` affiche ; `return` rend la valeur **réutilisable**.

</div>

```python
def ecart(mesure, reference):
    return mesure - reference

resultat = ecart(22, 20)
print(resultat)  # 2

if resultat > 0:
    print("Au-dessus")
```

---

<!-- _class: split -->

## Mettre les idées ensemble

<div>

Une fonction peut contenir une condition ; une boucle peut appeler la fonction.

Nous avons maintenant des outils pour organiser les instructions. Mais quelles **données** ces instructions manipulent-elles ?

</div>

```python
def signaler(mesure):
    if mesure > 30:
        print("Alerte :", mesure)

for mesure in [19, 32, 35]:
    signaler(mesure)

# Alerte : 32
# Alerte : 35
```

---

<!-- _class: split -->

## Une donnée possède un type

<div>

Une donnée représente une information : un nombre, un texte, une réponse vraie ou fausse…

Son **type** indique à Python comment interpréter la valeur et quelles opérations elle permet.

Ainsi, additionner des nombres et assembler des textes sont deux opérations différentes.

</div>

```python
print(19 + 3)       # 22
print("19" + "3")   # 193

# 19 est un nombre entier.
# "19" est un texte.
```

---

<!-- _class: split -->

## Découvrir un type avec type()

<div>

`type(valeur)` indique le type d'une valeur.

Une variable désigne une valeur : c'est donc le type de **cette valeur** que l'on observe.

La notation `<class 'int'>` annonce déjà le lien entre types et classes.

</div>

```python
mesure = 19
print(type(mesure))
# <class 'int'>

mesure = "19"
print(type(mesure))
# <class 'str'>
```

---

<!-- _class: split -->

## Nombres entiers et décimaux

<div>

`int` représente un entier : utile pour compter des jours ou des relevés.

`float` représente un nombre à virgule flottante : utile pour les mesures et les moyennes.

En Python, on écrit un **point** décimal. Les `float` peuvent être approximatifs.

</div>

```python
jours = 3
mesure = 19.5

print(type(jours))   # <class 'int'>
print(type(mesure))  # <class 'float'>
print(mesure / jours)  # 6.5
```

---

<!-- _class: split -->

## Chaînes de caractères : str

<div>

`str` représente du **texte** : nom d'une station, unité ou message.

Les guillemets font partie de la syntaxe ; ils ne sont pas inclus dans le texte.

Une f-string permet d'insérer des valeurs dans un message.

</div>

```python
ville = "Paris"
mesure = 19.5

message = f"{ville} : {mesure} °C"
print(message)       # Paris : 19.5 °C
print(type(ville))   # <class 'str'>
```

---

<!-- _class: split -->

## Booléens : bool

<div>

`bool` représente une réponse : `True` ou `False`.

Une comparaison produit un booléen. On peut le mémoriser puis l'utiliser dans une condition.

C'est utile pour indiquer, par exemple, si une alerte est active.

</div>

```python
mesure = 32
alerte = mesure > 30

print(alerte)        # True
print(type(alerte))  # <class 'bool'>

if alerte:
    print("Alerte chaleur")
```

---

<!-- _class: split -->

## Absence de valeur : None

<div>

`None` représente une **absence de valeur** : par exemple, une mesure indisponible.

Ce n'est ni zéro ni une chaîne vide.

On teste explicitement cette absence avec `is None`.

</div>

```python
mesure = None
print(type(mesure))
# <class 'NoneType'>

if mesure is None:
    print("Mesure indisponible")
```

---

<!-- _class: split -->

## Une série de mesures : list

<div>

Une `list` rassemble des valeurs dans un **ordre** ; elle peut être modifiée.

Elle convient à une série de températures successives. Les indices commencent à 0.

Une boucle peut parcourir directement ses éléments.

</div>

```python
mesures = [19.5, 20.0, 22.5]
print(type(mesures))  # <class 'list'>
print(mesures[0])     # 19.5

for mesure in mesures:
    print(mesure)
```

---

<!-- _class: split -->

## Un ensemble de valeurs : set

<div>

Un `set` regroupe des valeurs **uniques**, sans ordre garanti.

Il est utile pour connaître les villes distinctes présentes dans les relevés.

Pour tester la présence d'une valeur, on utilise `in`.

</div>

```python
villes = {"Paris", "Lyon", "Paris"}
print(type(villes))  # <class 'set'>
print(len(villes))   # 2
print("Lyon" in villes)  # True
```

---

<!-- _class: split -->

## Un groupe de valeurs : tuple

<div>

Un `tuple` regroupe des éléments ordonnés dont on ne peut pas remplacer les éléments.

Il convient par exemple à une position : latitude et longitude.

On peut accéder aux éléments par leur indice ou les déballer dans des variables.

</div>

```python
position = (48.86, 2.35)
print(type(position))  # <class 'tuple'>

latitude, longitude = position
print(latitude)       # 48.86
```

---

<!-- _class: split -->

## Associer des informations : dict

<div>

Un `dict` associe des **clés** à des valeurs.

Il permet de représenter un relevé avec des champs nommés, puis de retrouver une valeur par sa clé.

Les clés d'un dictionnaire sont uniques.

</div>

```python
releve = {
    "ville": "Paris",
    "temperature": 19.5,
}
print(type(releve))  # <class 'dict'>
print(releve["ville"])  # Paris
```

---

<!-- _class: split -->

## Les types déterminent les opérations

<div>

Une liste de mesures et un texte ne répondent pas aux mêmes besoins.

Python ne convertit pas automatiquement le texte `"2"` en nombre pour l'additionner à un entier.

Si le texte contient bien un entier, `int()` le convertit. Sinon, Python signale une erreur.

</div>

```python
texte = "2"
nombre = int(texte)

print(type(texte))   # <class 'str'>
print(type(nombre))  # <class 'int'>
print(nombre + 3)    # 5

# "2" + 3 provoquerait TypeError
```

---

<!-- _class: split -->

## Python et les objets

<div>

Python prend en charge la **programmation orientée objet** : on manipule des objets qui rassemblent des données et des comportements.

Une **classe** décrit un type d'objet ; une valeur de ce type est une **instance** de cette classe.

Beaucoup de types usuels, comme `str` et `list`, sont des classes.

</div>

```python
ville = "Paris"
mesures = [19.5, 20.0]

print(type(ville))    # <class 'str'>
print(type(mesures))  # <class 'list'>
```

---

<!-- _class: split -->

## Attributs et méthodes

<div>

Un **attribut** est une information accessible sur un objet ; certaines classes exposent des attributs sous forme de propriétés.

Une **méthode** est une fonction associée à un objet.

On utilise le point pour y accéder ; on appelle une méthode avec des parenthèses.

</div>

```python
mesure = 19.5

print(mesure.real)  # 19.5
print(mesure.is_integer())
# False
```

---

<!-- _class: split -->

## Utiliser les méthodes d'un objet

<div>

Une chaîne possède des méthodes pour traiter du texte.

`upper()` renvoie une nouvelle chaîne en majuscules : ici, `ville` reste inchangée.

Les méthodes disponibles dépendent du type de l'objet.

</div>

```python
ville = "Paris"
majuscule = ville.upper()

print(majuscule)  # PARIS
print(ville)      # Paris
```

---

<!-- _class: split -->

## Une liste peut être modifiée

<div>

Les listes ont d'autres méthodes : `append()` ajoute un élément **à la liste existante**.

Contrairement à `upper()`, cette méthode modifie l'objet et renvoie `None`.

Lire la documentation permet de connaître ce comportement.

</div>

```python
mesures = [19.5, 20.0]
resultat = mesures.append(22.5)

print(mesures)   # [19.5, 20.0, 22.5]
print(resultat)  # None
```

---

<!-- _class: split -->

## Python sait se documenter

<div>

La fonction intégrée `help()` affiche l'aide disponible sur un type, un objet ou une fonction.

On peut explorer `str` ou demander directement l'aide d'une de ses méthodes.

Le contenu et sa langue dépendent de la documentation disponible ; ils ne remplacent pas toujours un cours.

</div>

```python
help(str)
help(str.upper)

# Dans un notebook, exécuter chaque
# appel pour consulter son aide.
```

---

<!-- _class: split -->

## Partir d'une valeur

<div>

Si l'on ne connaît pas le type d'une valeur, `type()` permet de l'identifier.

On peut ensuite demander l'aide de ce type ou celle d'une méthode de l'objet.

Dans l'aide, rechercher notamment le rôle, les arguments et le résultat.

</div>

```python
mesures = [19.5, 20.0]

print(type(mesures))  # <class 'list'>
help(type(mesures))
help(mesures.append)
```

---

<!-- _class: split -->

## Synthèse : un relevé réutilisable

<div>

La fonction reçoit une liste, vérifie le cas vide, puis **retourne** la moyenne.

L'appelant choisit ensuite comment utiliser le résultat.

Que devrait-on tester en plus du cas présenté ?

</div>

```python
def moyenne(mesures):
    if not mesures:
        return None
    return sum(mesures) / len(mesures)

resultat = moyenne([19, 20, 21])
print(resultat)  # 20.0
```

---

## À retenir

- Une **instruction** agit ; un **bloc** regroupe des instructions.
- Conditions, boucles et fonctions organisent leur exécution.
- Les données ont un **type**, qui détermine les opérations possibles.
- Les objets exposent des **attributs** et des **méthodes**.
- `type()` et `help()` aident à explorer et comprendre Python.

Tester notamment `moyenne([])` et `moyenne([0])`, puis poursuivre avec les TP.
