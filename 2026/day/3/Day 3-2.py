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

#Fonction qui vérifie si l'on a un carré a partir d'une position et d'une taille de coté
def est_carre(grille1, ligne1, colonne1, taille1):
    if taille1 <= 0:
        return False
    if taille1 > (len(grille1[0])) - colonne1:
        return False
    if taille1 > len(grille1) - ligne1:
        return False
    A = [ligne1, colonne1]
    B = [ligne1, colonne1 + taille1]
    C = [ligne1+taille1, colonne1]
    D = [ligne1+taille1, colonne1+taille1]
    N = [A,B,C,D]
    for i in N:
        if grille1[i[0]][i[1]] != '#':
            return False
    return True

# Faire une fonction de balayage et de comptage :
    #continue	Passe à l'itération suivante
    #break	    Arrête la boucle
    #return 	Quitte la fonction
    #Donc utiliser continue pour passer tous les '.' et trouver un '#' et return pour bien selectionner les dis '#'
def balayage(grille1):
    Nb_carré = 0
    for y in range(len(grille1)):
        for i in range(len(grille1[y])):
            colonne1 = i
            ligne1 = y
            distance_colonnes = len(grille1[0]) - colonne1 -1
            distance_lignes = len(grille1) - ligne1 -1
            maxtaille = min(distance_colonnes, distance_lignes)
            if grille1[y][i] == '.':
                continue
            for j in range(1,maxtaille+1):
                taille1 = j
                if est_carre(grille1,ligne1,colonne1,taille1):
                    Nb_carré += 1
    return Nb_carré
                # if est_carre(grille1,ligne1,colonne1,taille1):
                #     print(ligne1,"ligne")
                #     print(colonne1,"colonne")
                #     print(taille1,"taille")
                #     print(est_carre(grille1,ligne1,colonne1,taille1))

#Solution :
print(balayage(grille))