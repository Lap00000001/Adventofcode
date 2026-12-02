#Import
from pathlib import Path
fichier_cible = Path(__file__).parent / 'input.txt'
with open(fichier_cible, 'r') as f:
    contenu1 = f.read()
contenu2 = list(contenu1)
contenu = []
contenu3 = []
#Transformer contenu1 en contenu (sa version optimiser)
    #comme on commence par r l'ordre seras toujours le même épuiser les lettre dans cette ordre la :
    # R -> V -> B -> G -> Y -> O
dico={}
for i in contenu2:
    if i in dico:
        dico[i] += 1
    else:
        dico[i] = 1
def creatcontenu(dico1):
    for i in 'rvbgyo':
        print(i)
        z = dico1.get(i, 0)
        print(z)
        w = 0
        while w != z:
            contenu3.append(i)
            w += 1
    return contenu3
contenu = creatcontenu(dico)
print(contenu)

#Mise en place
y = int()
solution = int(0)
poid = 0
position = 'r'
couleurs = ['r', 'o', 'y', 'g', 'b', 'v']
nbc = 6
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
print("La solution est : ")
print(FonctionSolution(contenu))