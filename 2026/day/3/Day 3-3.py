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

#Solution :
print(balayage(grille))

# le cone est - sud ne devrais pas pouvoir compter deux fois un même carré :
# sur un carré posé a plat, on prends le A, puis on cherche les B sur la lignes, quand on en trouve on cherche les C et D
# en dessous, si le B est sur une lignes en dessous on le C et le D seront en dessous vers la gauche, donc imaginons le cas
# critique qu'on pourrais exclure du B en direction du sud, on aurait un carré a plat, mais on chercherais seulement les
# C et D a purement à gauche, ainsi il me semble totalement impossible de compter 2 fois le meme carré, par
# contre est ce que je suis sur de ne raté aucun carré pas vraiment sur, (Mes B seront donc rechercher dans
# genre de cone qui seras a partir de A vers l')est (la droite) jusqu('au sud (le bas) donc dans un cone de
# 90% en dessous de la ligne de A mais a droite de la colonne de A))
# j'espere qu'en balayant les A ligne aprés lignes, puis que pour chaque A on balaye B dans un cone borné (Limite 1 :
# pas de sortie du cone Est - Sud ni de la grille) puis pour chaque B trouvé tester LA valeur unique de C (car il n'y
# auras pas deux) mais juste avant en bornant aussi (limite 2 C qui ne sort pas de la grille a gauche) et pour chaque C valide
# tester LE D et si le D est aussi valide faire += 1 sur un compteur puis renvoyer le compteur tout a la fin)

# en coordonnées , en mode vecteur
# Delta ligne = ligne_B-ligne_A
# Delta colonne = colonne_B-colonne_A

# trigonométrie - complexe ? =)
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

#avec les complexe :
# z = x + iy
# x partie réelle, axe horizontal.
# y partie imaginaire, axe vertical.
# i nombre imaginaire tel que i²=-1.
# la partie imaginaire est bien sur l'axe des ordonnées, et la partie réelle sur les abscisse

# z = r(cos(theta) + i*sin(theta))
# r le module, la longueur du vecteur.
# theta son angle par rapport a l'horizontal.

# x² + y² = 1
# P(45°) = (cos45°,sin45°) = ( racine(2)/2,racine(2)/2 )        /°
# P(330°) = (cos330°,sin330°) = ( racine(3)/2, -1/2 )           \,
# P(225°) = (cos225°,sin225°) = ( -racine(2)/2,-racine(2)/2 )  ,/

# donc multiplier par i ou par -i c'est faire cette rotation à 90° dans le sens anti horraire ou horraire <3

# pour les autres angles que 90° check la formule d'Euler :
# e^(i*theta) = cos(theta) + i*sin(theta)
# z' = z x e^(i*theta)

# multiplier notre vecteur par ce complexe fait tourner notre vecteur de theta sans changer sa longueur

# pour résumé :
# Multiplication	    Rotation
# z x i	                    +90°
# z x -1	                180°
# z x -i        	        -90°
# z x e^(i\theta)	        θ (theta)

# notre probléme : on a deux point qui forme un vecteur, A et B qui forment AB
# v = (xB-xA)+i(yB-yA)
# déplacement perpendiculaire (rotation) :
# vc = i x v
# vc = -i x v


