#Import
from pathlib import Path

fichier_cible = Path(__file__).parent / 'input.txt'
with open(fichier_cible, 'r') as f:
    contenu = f.read()
#liste_contenu = list(contenu)

#Mise en place
#nbc1 = input("nombre de couleurs ? ")
#nbc = int(nbc1)
y = int()
solution = int(0)
poid = 0
#couleurs = []
#while y != nbc:
#    couleurs.append(input(f"(1 lettre puis touche entrée) {couleurs} "))
#    y += 1
#print(couleurs)
#position = input("position de départ ? ")
#
############  à retirer ################
position = 'r'
couleurs = ['r', 'o', 'y', 'g', 'b', 'v']
nbc = 6
#########################################
DestinationIndice = (contenu[0])
IndicePosition = couleurs.index(str(position))
IndiceDestination = couleurs.index(str(DestinationIndice))


#Résolution

def FonctionSolution(y):
############# à retirer ? ##########
    position = 'r'
####################################
    solution = 0
    for i in y:
        destination = i
        IndicePosition = couleurs.index(str(position))
        IndiceDestination = couleurs.index(str(destination))
        poid = 6 if (IndiceDestination-IndicePosition) == 0 else (IndiceDestination-IndicePosition) % 6
        # valeur_si_vrai if condition else valeur_si_faux
        solution += poid
        position = i
    return solution
print(FonctionSolution(contenu))
#print(FonctionSolution(liste_contenu))
