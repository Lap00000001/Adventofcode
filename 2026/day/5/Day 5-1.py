## Export
from pathlib import Path
file1 = Path(__file__).parent /'input.txt'
with open(file1, 'r') as file2:
    contenu = file2.read()
####################################
# Ici on va modifier notre fichier en fonction de ce que l'on voudras:
## Le parsing de l'input
# Le texte [*5] [bksp] [1->9] doit devenir une liste de fonctions. Les pistes :
# .split() découpe sur les espaces, puis .strip("[]") retire les crochets!
####################################
def parseur(contenu1):
    propres = contenu1.split()
    morceaux = []
    for elements in propres:
        morceaux.append(elements.strip("[]"))
    return morceaux
parsed_input = parseur(contenu)

## Etat initial
####################################
# en général int global est pas mal
#
# le str(B) + str(A) pour le bouton A.
# bksp => int(A//10)
# oct en int
#
# Opérations ensemblistes
# a = {1, 2, 3}
# b = {3, 4, 5}
# print(a | b)  # {1, 2, 3, 4, 5} - union
#
# sum(mon_set) retourne la somme de tous les éléments.
#
# Le set est la solution a tous mes problèmes : un ensemble qui ne garde que des valeurs distinctes,
# donc il fait le "chaque nombre compté une seule fois".
####################################
ecran = 0

## Moteur d'opérations (chaque bouton est une transformation de l'état)
####################################
# startswith("*"), "->" in texte et texte.isdigit() te permettent d'identifier le type de bouton ;
# split("->") récupère A et B d'un coup, par déballage (a, b = ...).
## Une fonction peut être rangée dans une liste ou un dictionnaire, puis appelée plus tard :
#
# def double(x):
#     return x * 2
#
# operations = {"double": double, "neg": lambda x: -x}
# print(operations["neg"](5))   # -5
#
## les structures de données :
# buttons = [
#   {"name": "add_3","operation": ...},
#   {"name": "multiply_5","operation": ...}
#   {"name": "backspace","operation": ...},
# ]
#
# Closure
# Le problème est plus subtil : [*5] et [*11] sont la même famille de bouton, avec un paramètre différent. Il te faut
# donc des fonctions qui fabriquent des fonctions (on appelle ça une fermeture, ou closure) :
#
# def faire_ajout(k):
#     def ajout(x):
#         return x + k
#     return ajout
#
# plus3 = faire_ajout(3)
# print(plus3(10))   # 13
#
# Chaque appel à faire_ajout mémorise son propre k. Pour chacun de tes 6 types de boutons, tu écris une telle fabrique.
# garde pour chaque bouton son nom et sa fonction, par exemple une liste de dictionnaires comme dans ta note,
# {"name": "*5", "operation": fonction}.
####################################
### Fabriques (une par famille de bouton) ou Closure
# on à 4 bouton possible, un juste un nombre, un un symbole * et un nombre, un un symbole / et un nombre et un dernier deux nombre et un symbole ->
def creer_bouton(symbole, k):

    if symbole == 'oct':
        def transf_octale(k):
            return int(format(k, "o"))

    if symbole == 'bksp':
        def transf_backspace(k):
            return (k // 10)

    if symbole == '':
        def tranf_append(x):
            return (str(x)+str(k))

    if symbole == '+':
        def transf_add(x):
            return x+k

    if symbole == '*':
        def transf_mult(x):
            return x*k

    if symbole == '->':
        def transf(x):
            for i in x:
                if i == k[0]:
                    x[len(i)] = k[1]

### Boutons sans paramétre
# oct et bksp :
# def transf_octale(x):
#     return int(format(x,"o"))
#
# def transf_backspace(x):
#     return (x//10)

### Distributeurs (faire_bouton(token) qui identifie le type du morceaux, appelle la bonne fabrique, et renvoie le dictionnaire {"name": ..., "operation": ...} de ta note
def faire_bouton(token1):
    for token in token1:
        if token.startwith("*"):
            symbole = '*'
            k = token #enlever le *
        elif token.startwith("/"):
            symbole = '/'
            k = token #enlever le /
        elif "->" in token:
            symbole = '->'
            (k[0],k[1]) = split("->")
        elif "oct" in token:
            symbole = 'oct'
        elif "bksp" in token:
            symbole ='bksp'
        else:
            symbole = ''
            k = token


## Exploration des séquances (1 pressions, 2 pressions, 3 pressions, dans chaque ordre)
#####################################
# Pour chaque niveau, tu appliques chaque bouton à chaque valeur du niveau précédent.
# le nombre de pressions doit être un paramètre, pas un 3 écrit en dur : la partie 2 changera probablement ce chiffre, ou
# demandera un nombre minimal de pressions pour atteindre une cible ;
# si l'exploration explose, garde un set des valeurs déjà vues pour ne pas les redévelopper. Une valeur atteinte au niveau
# 1 donnera les mêmes successeurs au niveau 2 que si elle était atteinte au niveau 2, mais avec moins de pressions restantes,
# donc réfléchis bien avant de l'écarter (c'est une première idée de programmation dynamique). Si la partie 2 ne demande
# que « combien de pressions au minimum », la garder devient très naturel.
####################################
def exploration(parsed_input1):


## Ensemble des résultats (eliminer les doublons, conserver les valeurs distincctes)
####################################
# Le set est la solution a tous mes problèmes
####################################

## Résultat (somme des valeurs + print)
print(sum(exploration(parsed_input)))


## check les parcours de séquences, éventuellement la programmation dynamique si l'exploration devient trop importante.
#
## Les pièges de l'énoncé à tester
# [A] sur 0 remplace au lieu d'ajouter ;
# [/A] arrondit vers le bas : regarde la différence entre / et //, y compris sur de petits nombres ;
# [oct] donne les chiffres de l'écriture octale, qu'on relit comme un nombre décimal. Regarde format(123, "o"), ou oct(123)
# et ce qu'il y a au début de la chaîne ;
# [bksp] sur un nombre à un chiffre donne 0.