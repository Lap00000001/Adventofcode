from pathlib import Path
fichier = Path(__file__).parent /'input.txt'
with open(fichier, 'r') as MonFichier:
    contenu = MonFichier.read()
# check this for learn a nice thing : "print(*liste, sep='')"
liste = ["".join(str(v).replace("\n", "") for v in contenu)]

def paterne(terme):
    for p in range(1,len(terme)+1):
        paterne1 = ['?'] * p
        for position_lettre, lettre in enumerate(terme):
            position_motif = position_lettre % len(paterne1)
            lettre_paterne = paterne1[position_motif]
            if lettre == '?':
                continue
            elif lettre_paterne == '?' or lettre == lettre_paterne:
                if lettre_paterne == '?':
                    paterne1[position_motif] = lettre
                else:
                    continue
            else:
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