import math
from pathlib import Path
fichier_cible = Path(__file__).parent/'input.txt'
with open(fichier_cible, 'r') as file1:
    contenu = file1.read()
listeSTR = contenu.splitlines()
for i in range(len(listeSTR)):
    listeSTR[i]=int(listeSTR[i])
dico={}
for i in listeSTR:
    dico[i] = dico.get(i, 0) + 1
classement = sorted(dico.items(),key=lambda paire:paire[1])
def solution(i):
    key1=[]
    for y in i:
        key1.append(y[0])
    return math.prod(key1)
print(solution(classement[:3]))
#Pour passer à la solution Day 1-3 :
#read_text() remplace ton open() et ton read().
#map(int, ...) convertit directement chaque élément en entier.
#math.prod(x[0] for x in ...) évite de créer une liste intermédiaire et supprime ta fonction solution()