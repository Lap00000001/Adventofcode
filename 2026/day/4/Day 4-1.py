#import
from pathlib import Path
fichier = Path(__file__).parent /'input.txt'
with open(fichier, 'r') as MonFichier:
    contenu = MonFichier.read()
liste = contenu.splitlines()

# for i in range(len(liste)):
#     max_taille=0
#     if len(liste[i]) > max_taille:
#         max_taille = len(liste[i])
# print(max_taille)
# taille max ici de 6
# print(len(liste))
# ici il y a 4022 termes dans notre liste

# Pour résoudre ce probléme il faudrait le réduire a des cas d'usage et a des exceptions, il y auras peut etre quelques
# choses a faire en transformant les lettres en chiffre et en tentant de faire des modulo
# dans tous les cas simple il faut préciser "ou '?'"
# cas simple 1 il n'y a qu'un type de lettre, le poids est 1
# cas simple 2 il y a deux type de lettre ET le paterne est respecté (lettre 1 présente a chaque modulo 2, lettre deux
#                   a chaque (1+ modulo2)), le poids est de 2
# cas compliqué du cas simple 2 : il n'y a que deux lettres mais elle ne respectent pas le paterne, poids entre 3 et 6 à détaillé
# cas simple 3 : il y a 3 type de lettre ET le paterne est respecté, poids de 3
# cas compliqué du cas simple 3 : il n'y a que trois lettres mais elle ne respectent pas le paterne, poids entre 4 et 6 à détaillé
# cas simple 4 : il n'y a que 4 type de lettre ET le paterne est respecté, poids de 4
# cas compliqué du cas simple 4 : il n'y a que quatre lettres mais elle ne respectent pas le paterne, poids entre 5 et 6 à détaillé
# cas simple 5 : il n'y a que 5 type de lettre ET le paterne est respecté, poids de 5
# cas compliqué du cas simple 5 : il n'y a que trois lettres mais elle ne respectent pas le paterne, poids entre 6 ... pas forcément a détaillé du coup ?
# cas simple 6 : il y a 6 type de lettre,le poids de 6

# faire une fonction paterne_est_respecté appelé paterne
#   avec du modulo terme qui se repete, etc
# faire une fonction qui compte le nombre de termes differents sans compter les ?
# faire une fonction qui fait le triage et les 6 cas simple et cas compliqué avec un n
# pour les cas simple n compris entre 2 et 5 et pour les cas compliqué n compris entre 2 et 4

def nombre_de_lettres(terme):
    n=0
    seq=[]
    seq.append('?')
    for i in range(len(terme)):
        if terme[i] in seq:
            continue
        else:
            n += 1
            seq.append(terme[i])
    return n

def paterne(terme,n1):
    terme1 = terme
    liste1=list(terme1)
    paterne1 = {}
    for i in liste1:
        if i =='?':
            continue
        else:
            paterne1[i]=liste1[len(i)]
    return paterne1

def main(liste2):
    for i in liste2:
        n = nombre_de_lettres(i)
        print(paterne(i,n))
        print (n)
main(liste)

#bon aprés test il va falloir retoucher un poil paterne1 de la fonction paterne, elle renvoie bien un dictionnaire, on
# voulait un dictionnaire avec les differentes lettres en clé mais on ne peux pas avoir 2 fois la même clé ...
# comment faire pour construire un dictionnaire qui rassemble le motif minimale dans ses termes, ... et peut etre un
# autre dictionnaire avec le reste des termes, et leurs position dans le mot en valeur, et ensuite s'assuré que le modulo des lettre du paterne
# est valide avec les lettre du deuxieme dictionnaire ?