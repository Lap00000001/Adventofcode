## Export
from pathlib import Path
file1 = Path(__file__).parent /'input.txt'
#file1 = Path(__file__).parent /'exemple.txt'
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

## Moteur d'opérations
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

# Distributeurs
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

## Check-test
def test(x):
    for bouton in catalogue:
     print(bouton["name"])
     print(bouton["operation"](x))
#test(11)

## Exploration des séquances (nombre de pression illimité mais le bouton ne feras rien si il dépasse 4 digit affiché sur l'écran)
def exploration(parsed_input1):
    limite = 10000
    niveau_precedent = ecran[:]
    niveau_actuel = []
    set_niveau_precedent = set(ecran[:])
    set_niveau_actuel = set([])
    mon_set = set()
    frontiere = True
    while frontiere:
        #print(len(niveau_precedent))
        for terme in set_niveau_precedent:
            for bouton in catalogue:
                sortie = (bouton["operation"](terme))
                if sortie == terme:
                    continue
                elif sortie >= limite:
                    continue
                else:
                    niveau_actuel.append(sortie)
                    set_niveau_actuel.add(sortie)
        taille_avant = len(mon_set)
        mon_set.update(niveau_actuel)
        taille_apres = len(mon_set)
        niveau_precedent = niveau_actuel[:]
        set_niveau_precedent.update(set_niveau_actuel)
        niveau_actuel = []
        set_niveau_actuel = set()
        if taille_avant == taille_apres:
            frontiere = False
    return mon_set

## Résultat
print(sum(exploration(parsed_input)))