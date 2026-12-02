#Import
from pathlib import Path

fichier_cible = Path(__file__).parent / 'input.txt'
with open(fichier_cible, 'r') as f:
    contenu1 = f.read()
contenu2 = list(contenu1)
contenu = []
contenu3 = []
#Transformer contenu1 en contenu (sa version optimiser)
    #comme on commence par r l'ordre seras toujours le meme épuiser les lettre dans cette ordre la :
    # R -> V -> B -> G -> Y -> O
dico={}
for i in contenu2:
    #dico = dico.get(i, 0) + 1
    # ou
    if i in dico:
        dico[i] += 1
    else:
        dico[i] = 1
def creatcontenu(dico1):
    for y in 'rvbgyo':
        i = y
        w = 0
        for i in dico1:
            z = dico1[i]
            while w != z:
                contenu3.append(i)
                w+1
    return contenu3
contenu = creatcontenu(dico)

    #on veut append a notre liste contenu r le nombre de fois (z) (la valeur de la paire clé/valeur r/nombre d'occurence) de
    # la valeur, puis quand le nombre de r à était ajouter continuer avec chaque autre lettre, donc probablement un for y dans
    # une liste de 'rvbgyo' et i dans notre dico qui devras nous ressortir la valeur (z) associé avec la lettre (le y d'au dessus)
    # et la append dans une boucle while x != z et en théorie ça ... fonctionne ?


#Mise en place
nbc1 = input("nombre de couleurs ? ")
nbc = int(nbc1)
y = int()
solution = int(0)
poid = 0
couleurs = []
while y != nbc:
    couleurs.append(input(f"(1 lettre puis touche entrée) {couleurs} "))
    y += 1
print(couleurs)
position = input("position de départ ? ")
DestinationIndice = (contenu[0])
IndicePosition = couleurs.index(str(position))
IndiceDestination = couleurs.index(str(DestinationIndice))

#Résolution
def FonctionSolution(y):
    position = 'r'
    solution = 0
    for i in y:
        destination = i
        IndicePosition = couleurs.index(str(position))
        IndiceDestination = couleurs.index(str(destination))
        poid = 6 if (IndiceDestination-IndicePosition) == 0 else (IndiceDestination-IndicePosition) % 6
        solution += poid
        position = i
    return solution
print(FonctionSolution(contenu))