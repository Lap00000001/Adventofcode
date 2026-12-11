#import
from pathlib import Path
fichier = Path(__file__).parent /'input.txt'
with open(fichier, 'r') as MonFichier:
    contenu = MonFichier.read()
liste = contenu.splitlines()


# prends les n premiers termes du code barre et on teste si les lettre se
# repette modulo la taille du nombre de premier terme dans notre test et si oui on renvoie ce nombre
# sinon augmenter la valeur de n de 1

def paterne(terme):
    terme1 = terme
    liste1=list(terme1)
    paterne1 = []
    n2 = 0
    while n2 != len(terme):
        paterne1.append(terme[n2])
        for position_lettre, lettre in enumerate(terme):
            position_motif = position_lettre % len(paterne1)
            lettre_paterne = paterne1[position_motif]
            if lettre =='?' or lettre_paterne == '?' or lettre == paterne1[position_motif]:
                continue
            else:
                n2 += 1
                break
        else:
            n = len(paterne1)
            return n
    n = len(terme)
    return n


def main(liste2):
    n_total = 0
    for terme in liste2:
        n = paterne(terme)
        n_total += n
    return n_total
print(main(liste))