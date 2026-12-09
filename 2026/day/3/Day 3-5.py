#Importer
from pathlib import Path
fichier = Path(__file__).parent /'input.txt'
with open(fichier, 'r') as MonFichier:
    contenu = MonFichier.read()

#Transformer en liste de liste appelé grille
lignes = contenu.splitlines()
grille = []
for i in range(len(lignes)):
    grille.append(list(lignes[i]))
    #utiliser la liste avec grille[ligne][colonne]

# vérifier les bornes du cones :
# Delta_ligne >= 0
# Delta_colonne > 0

# vérifier que B ne sort pas a droite ni en bas de la grille :


# Fonction qui vérifie si l'on a un carré a partir d'une position de A et d'une position de B :
def is_square(grille1, A, B):
    al,ac = A
    bl,bc = B
    Delta_ligne = (bl-al)
    Delta_colonne = (bc-ac)
    C = (bl+Delta_colonne,bc-Delta_ligne)
    D = (al+Delta_colonne,ac-Delta_ligne)
    N = [B, C, D]
    for ligne, colonne in N:
        if ligne<0 or ligne>=len(grille1):
            return False
        if colonne<0 or colonne>=len(grille1[0]):
            return False
        if grille1[ligne][colonne] != '#':
            return False
    return True

# Faire une fonction de balayage et de comptage :
def balayage(grille1):
    Nb_square = 0
    for ligneA in range(len(grille1)):
        for colonneA in range(len(grille1[ligneA])):
            if grille1[ligneA][colonneA] == '.':
                 continue
            for colonneB in range(colonneA+1,len(grille1[0])):
                bc = colonneB
                for ligneB in range(ligneA,len(grille1)):
                    bl = ligneB
                    if grille1[ligneB][colonneB] == '.':
                        continue
                    A = (ligneA,colonneA)
                    (al, ac) = A
                    B = (bl,bc)
                    Delta_ligne = (bl - al)
                    Delta_colonne = (bc - ac)
                    if Delta_ligne < 0:
                        return False
                    if Delta_colonne <= 0:
                        return False
                    if is_square(grille1,A,B):
                        Nb_square += 1
    return Nb_square

#Solution :
print(balayage(grille))