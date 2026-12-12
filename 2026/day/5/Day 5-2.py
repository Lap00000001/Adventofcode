## Export
from pathlib import Path
file1 = Path(__file__).parent /'input.txt'
with open(file1, 'r') as file2:
    contenu = file2.read()

def parseur(contenu1):
    propres = contenu1.split()
    morceaux = []
    for elements in propres:
        morceaux.append(elements.strip("[]"))
    return morceaux

parsed_input = parseur(contenu)

## Etat initial
ecran = []
ecran.append(0)

## Moteur d'opérations (chaque bouton est une transformation de l'état)
# Closure - Fabriques
def closure(symbole, k):

    if symbole == 'oct':
        def transf_octale(x):
            return int(format(x, "o"))
        return transf_octale

    elif symbole == 'bksp':
        def transf_backspace(x):
            return (x // 10)
        return transf_backspace

    elif symbole == '':
        def transf_append(x):
            return int(str(x)+str(k))
        return transf_append

    elif symbole == '+':
        def transf_add(x):
            return x+k
        return transf_add

    elif symbole == '*':
        def transf_mult(x):
            return x*k
        return transf_mult

    elif symbole == '/':
        def transf_div(x):
            x1 = int(x)
            return x1//k
        return transf_div

    elif symbole == '->':
        def transf(x):
            x2 = str(x)
            x1 = x2.replace(k[0],k[1])
            return int(x1)
        return transf
    else:
        return None

## Distributeurs (faire_bouton(token) qui identifie le type du morceaux, appelle la bonne fabrique, et renvoie le dictionnaire {"name": ..., "operation": ...} de ta note
catalogue = []

def distributeur(liste):
    for token in liste:
        if token.startswith("*"):
            symbole = '*'
            k = int(token[1:])

        elif token.startswith("/"):
            symbole = '/'
            k = int(token[1:])

        elif "->" in token:
            symbole = '->'
            a,b = token.split("->")
            k = [str(a),str(b)]

        elif token == "oct":
            symbole = 'oct'
            k = None

        elif token == "bksp":
            symbole ='bksp'
            k = None

        else:
            symbole = ''
            k = str(token)

        operation = closure(symbole,k)
        if operation is None:
            print("Bouton invalide")
            continue
        bouton =  {
    "name": token,
    "operation": operation
}
        catalogue.append(bouton)

distributeur(parsed_input)

# Check si ça marche :
# for bouton in catalogue:
#     print(bouton["name"])
#     print(bouton["operation"](10))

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
    niveau_max = int(input("Nombre maximum de pressions : "))
    niveau_precedent = ecran[:]
    niveau_actuel = []
    mon_set = set()
    for valeur in range(niveau_max):
        for terme in niveau_precedent:
            for bouton in catalogue:
                niveau_actuel.append(bouton["operation"](terme))
        mon_set.update(niveau_actuel)
        niveau_precedent = niveau_actuel[:]
        niveau_actuel = []
    return mon_set
## Résultat (somme des valeurs + print)
print(sum(exploration(parsed_input)))
# sum(mon_set) retourne la somme de tous les éléments.



## check les parcours de séquences, éventuellement la programmation dynamique si l'exploration devient trop importante.
#
## Les pièges de l'énoncé à tester
# [A] sur 0 remplace au lieu d'ajouter ;
# [/A] arrondit vers le bas : regarde la différence entre / et //, y compris sur de petits nombres ;
# [oct] donne les chiffres de l'écriture octale, qu'on relit comme un nombre décimal. Regarde format(123, "o"), ou oct(123)
# et ce qu'il y a au début de la chaîne ;
# [bksp] sur un nombre à un chiffre donne 0.