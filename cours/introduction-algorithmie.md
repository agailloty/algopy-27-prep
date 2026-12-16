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
    font-size: 40px;
    line-height: 1.25;
    padding: 45px 55px;
  }
  h1, h2 {
    color: #12355b;
  }
  h1 {
    font-size: 1.7em;
  }
  h2 {
    font-size: 1.3em;
  }
  strong {
    color: #075985;
  }
  code {
    font-size: 0.9em;
  }
  pre {
    background-color: #e8eef5;
    border-radius: 10px;
    padding: 18px 24px;
  }
  section::after {
    color: #52657a;
    font-size: 0.55em;
  }
---

# Algorithmie et programmation

## Du problème au programme

**Introduction aux fondamentaux Python**

---

## Aujourd'hui, nous allons…

- Comprendre ce qu'est un **algorithme**
- Passer d'un problème à des instructions
- Découvrir le rôle d'un langage de programmation
- Tester et améliorer une première solution

---

## Un ordinateur ne devine pas

Pour résoudre un problème, il faut lui donner des instructions :

1. **Précises** : chaque étape est compréhensible
2. **Ordonnées** : les étapes s'enchaînent
3. **Réalisables** : chaque action peut être exécutée

Un résultat inattendu est souvent une occasion de mieux préciser les instructions.

---

## Qu'est-ce qu'un algorithme ?

Une **suite finie d'instructions** permettant de résoudre un problème.

On peut le décrire en français, en pseudo-code ou dans un langage de programmation.

> L'algorithme décrit la solution ; le programme la traduit pour l'ordinateur.

---

## Exemple : préparer un thé

1. Faire chauffer de l'eau
2. Mettre un sachet dans une tasse
3. Verser l'eau chaude dans la tasse
4. Attendre quelques minutes, puis retirer le sachet

**Question :** que se passe-t-il si on change l'ordre ?

---

## Entrées → traitement → sortie

Un algorithme transforme des données pour obtenir un résultat.

**Entrées** : prix unitaire et quantité

**Traitement** : multiplier le prix par la quantité

**Sortie** : prix total

---

## Avant de coder : préciser le problème

**Objectif :** calculer le prix de plusieurs articles identiques.

- Données : prix unitaire et quantité
- Résultat attendu : prix total
- Exemple : 3 articles à 4 € → **12 €**

Hypothèse : la quantité est un entier positif ou nul, sans remise ni frais supplémentaires.

---

## Décrire la solution

En pseudo-code, on décrit la logique sans dépendre d'un langage :

```text
LIRE prix_unitaire
LIRE quantite
CALCULER total = prix_unitaire × quantite
AFFICHER total
```

Le pseudo-code aide à réfléchir avant de s'occuper de la syntaxe.

---

## De l'algorithme au programme

Un **langage de programmation** permet d'écrire des instructions selon des règles précises.

Voici la même idée en Python :

```python
prix_unitaire = 4
quantite = 3
total = prix_unitaire * quantite
print(total)
```

Résultat affiché : `12`

---

## Les variables : nommer des valeurs

```python
prix_unitaire = 4
quantite = 3
total = prix_unitaire * quantite
```

- Une **variable** associe un nom à une valeur.
- `=` affecte la valeur de droite au nom de gauche.
- Des noms explicites rendent le programme plus lisible.

---

## Trois façons d'organiser les instructions

**Séquence** : exécuter des étapes dans l'ordre.

**Condition** : choisir une action selon une situation.

**Répétition** : refaire une action plusieurs fois.

Ces structures se combinent pour résoudre des problèmes plus complexes.

---

## Faire un choix : la condition

Par exemple, déterminer si une personne est majeure :

```python
age = 18

if age >= 18:
    print("Majeur")
else:
    print("Mineur")
```

La condition `age >= 18` est soit vraie, soit fausse.

---

## Répéter une action : la boucle

Pour afficher les nombres de 1 à 3 :

```python
for nombre in range(1, 4):
    print(nombre)
```

Résultat : `1`, puis `2`, puis `3`.

Avec `range(1, 4)`, la borne de fin **4 est exclue**.

---

## Tester, c'est chercher à comprendre

Pour le calcul du prix total :

| Prix unitaire | Quantité | Résultat attendu |
| :--- | :--- | :--- |
| 4 € | 3 | 12 € |
| 4 € | 0 | 0 € |
| 2,50 € | 2 | 5 € |

Tester un exemple courant et des **cas limites** aide à repérer les erreurs.

---

## Les erreurs font partie de l'apprentissage

- **Syntaxe** : Python ne comprend pas l'instruction.
- **Exécution** : un problème survient pendant le programme.
- **Logique** : le programme fonctionne, mais le résultat est faux.

Lire le message, localiser le problème, modifier, puis **tester à nouveau**.

---

## À vous de jouer

Une salle peut accueillir **30 personnes**.

Imaginez un algorithme qui indique si un groupe peut y entrer.

1. Quelle est l'entrée ? Quelle est la sortie ?
2. Quelle condition faut-il vérifier ?
3. Que doit-on afficher pour 30 et pour 31 personnes ?

---

## Une solution possible

```text
LIRE nombre_de_personnes
SI nombre_de_personnes <= 30
    AFFICHER "Le groupe peut entrer"
SINON
    AFFICHER "La salle est trop petite"
```

Pour **30 personnes**, le groupe peut entrer.
Pour **31 personnes**, la salle est trop petite.

---

## À retenir

**Algorithme** : une méthode pour résoudre un problème.

**Programme** : cette méthode écrite dans un langage exécutable.

**Démarche** : comprendre → décomposer → coder → tester.

### Prochaine étape : découvrir Python avec le TP0
