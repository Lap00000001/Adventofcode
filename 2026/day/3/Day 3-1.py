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

# Définir une fonction carré (avec 2 parametre) qui renvoie True quand c'est bien un carré
    # est_carre(grille, ligne, colonne, taille)
    # c'est un carré si on ajoute la meme quantité à chaque coordonnées :
    # (6;5 comme point d'en haut a gauche, le point d'en bas a droite seras forcement une coordonné qui match avec (n+6;n+5))
    # exemple n = 5 et coordonnée de départ (10,20)
    # donc haut gauche (10,20) (on appeleras (Al,Ac), bas droite (15,25) c'est a dire (Dl,Dc) et Dl = Al +n
    # Dc = Ac + n,
    # (Bl,Bc) coin superieur droit avec Bl = Al et Bc = Dc
    # et (Cl,Cc) le coin inferieur gauche avec Cl = Dl et Cc = Ac
    # (et aussi Cl = Al + n mais useless si on a mis en place le reste)
    # il faudras mettre une limite dynamique en effet du genre ligneTotale - Ac > n

def trois_points(ligne1, colonne1, taille1):
    B=[ligne1, colonne1+taille1]
    C=[ligne1+taille1, colonne1]
    D=[ligne1+taille1, colonne1+taille1]
    return B, C, D

def est_carre(grille1, ligne1, colonne1, taille1):
    if taille1 > (len(grille1[1])) - colonne1:
        return False
    if taille1 > len(grille1) - ligne1:
        return False
    if grille1[ligne1][colonne1] != '#':
        return False
    B, C, D = trois_points(ligne1, colonne1, taille1)
    if grille1[B[0]][B[1]] == '#' and grille1[C[0]][C[1]] == '#' and grille1[D[0]][D[1]] == '#':
        return True
# Faire une fonction de balayage et de comptage qui vérifie chaque carré et compte quand la fonction carré renvoie un true
    #continue	Passe à l'itération suivante
    #break	    Arrête la boucle
    #return 	Quitte la fonction
    #Donc utiliser continue pour passer tous les '.' et trouver un '#'
    # et return pour bien selectionner les dis '#' ?
    # et break pour eviter d'avoir n > a la place sur la grille ?
def balayage(grille1,ligne1,colonne1):
    for y in range(len(grille1)):
        for i in range(len(grille1[1])):
            taille1 = i

#Bon ça marche pas et j'ai pas encore trouver comment je vais prendre la derniere partie je verrais ce w e !

