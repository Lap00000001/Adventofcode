#Import
from pathlib import Path

fichier_cible = Path(__file__).parent / 'input.txt'
with open(fichier_cible, 'r') as f:
    contenu = f.read()

#Mise en place
    #Fonction DefList & listes de poids

    #Fonction SetStart

#Résolution
    #utiliser la variable qui contient l'input, ainsi que le start et les listes de poids pour calculer la distance totale

#je pense que je vais commencé mon résonnement avec une liste de couleur beaucoup plus courte comme rouge vert bleu :
# rvb
# si on commence par etre en position r (il nous faudrait une variable position qu'on fixe avec un input au début, et qui
# s'actualise a chaque étape (chaque boucle) de notre script)
# alors le poid de v serait 1, le poids de b serait 2 et le poids de r serait trois
# si on commence en position v (vbr)
# alors b à un poids de 1, r un poids de 2 et v un poids de 3
# si on commence en position b (brv)
# b =3 r =1 et v = 2
# bref il nous faudrait déja un moyen de rentré les couleurs hihihi quand on aurait 17 couleurs differentes qu'on nomerrais
# en hexadecimale 1, 2, 3, 4, 5, 6, 7, 8, 9, A, B, C, D, E, F, G, H en gros, puis on aurait une variable nbc qui determine
# la longueur de notre entré de liste de couleur, longueur 3 dans le premiers et longueur 6 dans le vrai exo 1 et longueur
# 17 dans mon deuxieme exemple, puis ça crearai nbc liste en automatisant la premiere aurait les elements de 0 a nbc, la
# seconde de 1 à nbc puis 0 etc ensuite en dessous chaque liste on défni un poid en fonction de chaque liste, dans la premiere
# configuration liste de couleur de la premiere a la nbc eme, le poids du premiere element (position 0) de la liste vaudrais nbc,
# le deuxieme (position 1) vaudrais 1 etc
# ensuite une fois qu'on a nbc listes de couleurs organisé, avec les nbc poids en dessous en fonction de l'ordre de la
# liste, ainsi quand on avance sur le sample données dans notre partie importation, a chaque items de ce sample on redéfini
# la posiont de départ (donc la position précédente) on selectione la bonne liste ainsi que les bon poids, et on incrémente
# du poids de l'item du sample suivant, jusqu'a ce qu'on ai atteint la solution.