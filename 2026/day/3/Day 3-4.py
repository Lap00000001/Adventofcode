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
def est_carre(grille1, A, B):
    al,ac = A
    bl,bc = B
    Delta_ligne = (bl-al)
    Delta_colonne = (bc-ac)
    # delta = (Delta_ligne,Delta_colonne)
    #### Ceci est facultatif si redondant avec les bornes de balayages :
    if Delta_ligne < 0:
        return False
    if Delta_colonne <= 0:
        return False
    ####
    # AB          A
    # DC        D   B
    #             C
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
    Nb_carré = 0
    for ligneA in range(len(grille1)):
        for colonneA in range(len(grille1[ligneA])):
            max_distance_colonnes_B = len(grille1[0]) - colonneA -1
            max_distance_lignes_B = len(grille1) - ligneA -1
            if grille1[ligneA][colonneA] == '.':
                 continue
            for colonneB in range(colonneA+1,max_distance_colonnes_B+1):
                bc = colonneB
                for ligneB in range(ligneA,max_distance_lignes_B+1):
                    bl = ligneB
                    if grille1[ligneB][colonneB] == '.':
                        continue
                    A = (ligneA,colonneA)
                    B = (bl,bc)
                    if est_carre(grille1,A,B):
                        Nb_carré += 1
    return Nb_carré

#Solution :
print(balayage(grille))

# en coordonnées , en mode vecteur
# Delta ligne = ligne_B-ligne_A
# Delta colonne = colonne_B-colonne_A

# trigonométrie
# sur un cercle de rayon 1
# x² + y² = 1
# P(90°) = (cos90°,sin90°) = (0,1)          ^
# P(0°) = (cos0°,sin0°) = (1,0)             ->
# P(270°) = (cos270°,sin270°) = (0,-1)      v
# P(180°) = (cos180°,sin180°) = (-1,0)     <-

#tourner un vecteur de 90° :
# (Delta x,Delta y)
# ses deux composantes et changer le signe de l'une d'elles.
# (-Delta y,Delta x) ou (Delta y,-Delta x)

# décomposont ensemble ce qu'on veut faire :
    # Nous voulons que notre fonction puisse balayer chaque A qui soit un # possible (ce qu'elle fait plus ou moins déja) lignes aprés lignes
    # Ensuite on s'arrete a chaque B qui soit un # possible dans un cone qui ai une coordonnée entre la position de A et le bord
    # de notre grille (bord droit) et entre la position de A et le bord de notre grille (bord du bas) FAIRE DES LIMITES
    # ensuite qu'a chaque AB positif, on trace un vecteur, qu'on cherche C puis si C aussi un # D, et si D # on ajoute dans une variable

#Limite 1 : pas de sortie du cone Est - Sud ni de la grille) limite 2 C qui ne sort pas de la grille a gauche)

# le cone de recherche de B :
# B ne peut jamais être au-dessus de A.
# B ne peut jamais être à gauche de A.
# B ne peut jamais être sur la même colonne que A.
#
# Donc, en coordonnées (ligne, colonne) :
# Delta ligne >= 0
# Delta colonne > 0

# la distance entre deux points :
# AB= racine[ (x2-x1)² + (y2-y1)² ]
# mais sur python :
# import math
# distance = math.dist(point1, point2)