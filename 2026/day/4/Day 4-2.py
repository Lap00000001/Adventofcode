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

# prends les n premiers termes du code barre et on teste si les lettre se
# repette modulo la taille du nombre de premier terme dans notre test et si oui on renvoie ce nombre
# sinon augmenter la valeur de n de 1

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
    paterne1 = []
    if n1>=len(paterne1):
        # Ici on va mettre un script qui fait varié le nombre te terme tester pour paterne 1 en rajoutant les lettres à paterne et en testant les modulo
        # for i in liste1:
        #     if i =='?':
        #         continue
        #     else:
    else:
# vérifier qu'il n'y a pas de '?' en dernier termes, sur les positions de "n1-6" jusqu'a -1
# return n1 si tous les termes finaux sont des ? (i=0 (signifie aucun des derniers caractere n'est pas un '?')
# return n1+i si "n1-7+i" n'est pas un '?' mais que de "n1-6+i" jusqu'à -1 oui, avec i compris entre 1 et (5-n1)
        return n1+i
    return n

def main(liste2):
    n_total = 0
    for terme in liste2:
        n = paterne(terme,nombre_de_lettres(terme))
        n_total += n
    return n_total
main(liste)