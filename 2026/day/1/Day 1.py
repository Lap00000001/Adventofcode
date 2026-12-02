#Import du fichier

import math

from pathlib import Path

fichier_cible = Path(__file__).parent/'input.txt'

with open(fichier_cible, 'r') as file1:
    contenu = file1.read()
listeSTR = contenu.splitlines()
for i in range(len(listeSTR)):
    listeSTR[i]=int(listeSTR[i])

#Traitement des données
dico={}
for i in listeSTR:
    #dico = dico.get(i, 0) + 1
    #cette ligne au dessus suffirait
    if i in dico:
        dico[i] += 1
    else:
        dico[i] = 1

#Analyse d'occurences
NbElement = 3
classement = sorted(
dico.items(),
key=lambda paire: paire[1],
reverse=True)
PreSolution=classement[:NbElement]
def solution(i):
    key1=[]
    for y in i:
        key1.append(y[0])
#    key2=(key1[0])
#    key2= [x * key2 for x in key1[:1]]
#    return key2
#   ou
#remplacer tous dans solution(i) par :
#    return math.prod(y[0] for y in i)
#   ou
    return math.prod(key1)

print(solution(PreSolution))
#sorted(dico,reverse=True)  prendrais les IDs et les classerais du plus grand au plus petits, on veut les occurences
#dico.items()  retourne une vue dynamique contenant les paires clé/valeur du dictionnaire du genre : dict_items([(75, 3), (76, 2), (82, 2)])
#key=lambda paire: paire[1]    => cle = paire[0]  et  valeur = paire[1]   donc ici "key" est le nom de la fonction
# lambda permet d'utiliser lambda (cf Third step sorting)
# paire: paire[1]  le premier paire est le paramétre de lambda et le second défini qu'on veux récupérer seulement la valeur
