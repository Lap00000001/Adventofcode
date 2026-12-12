#import
from logging.handlers import NTEventLogHandler
from pathlib import Path
fichier = Path(__file__).parent /'input.txt'
with open(fichier, 'r') as MonFichier:
    contenu = MonFichier.read()
liste = contenu.splitlines()

# paterne test et compte les poids des paternes valides
def paterne(terme):
    terme1 = terme
    liste1=list(terme1)
    paterne1 = []
    # n2 est notre valeur repére qui représente la taille de notre paterne, mais surtout le caractére qu'on va ajouter a notre paterne
    n2 = 0
    save = 0
    # tant que cette valeur est differente de la taille du code-barre, on continue de tester
    while n2 != len(terme):
        # on ajoute a notre potentiel paterne le premier caractere du code-barre
        paterne1.append(terme[n2])
        ############################################
        # tentative 1 : créer une boucle dans le while qui va vérifier et modifier la liste paterne1 pour eviter le '?'
        # compliqué / non concluent
        ############################################
        # slicing pour sauver notre liste
        # Compliqué / non concluent
        ############################################
        #
        # if save == 0:
        #     paterne1.append(terme[n2])
        #     paterne2 = paterne1[:n2]
        # else:
        #     paterne1 = paterne2[:n2]
        #     paterne1.append(terme[n2])
        #     save = 0

        # On ouvre une boucle for, qui va énumérer puis tester les caracteres de notre code-barre ainsi que leurs position
        for position_lettre, lettre in enumerate(terme):
            # on créer une valeur qu'on compareras aprés sur chaque terme du code-barre, en faisant un modulo de la taille du paterne
            position_motif = position_lettre % len(paterne1)
            # on compareras la valeur ci dessus a la valeur ci dessous, afin de faire correspondre notre paterne au code-barre
            lettre_paterne = paterne1[position_motif]
            # On créer une condition qui test si notre paterne correspond aux morceau du code-barre en liens avec les deux valeur ci dessus
            if lettre =='?' or lettre_paterne == '?' or lettre == paterne1[position_motif]:
                # Si notre paterne à des "?" il faudra essayer de les remplacer :
                if lettre_paterne == '?' and lettre != '?':
                    paterne1[position_motif] = lettre
                    # save = 0
                    continue
                # Si la valeur est bonne on continue en passant a la suivante
                continue
            # Sinon si la valeur n'est pas bonne, on sort du for (break) on ajoute le caractére suivant à notre paterne
            else:
                n2 += 1
                # save = 1
                break
        # Le else ci dessous est la sortie de notre for, il signifie "si tout à était tester" et avec au dessus "sans probléme"
        else:
            # alors notre return seras la taille de notre paterne qui match
            n = len(paterne1)
            return n
    # et ce return la est la pour s'assurer qu'il n'y ai pas de probléme avec la condition de notre while
    n = len(terme)
    return n

# main appelle la fonction paterne et compte le résultat
def main(liste2):
    n_total = 0
    for terme in liste2:
        n = paterne(terme)
        n_total += n
    return n_total
print(main(liste))

#Probléme de logique :
# si le premier terme de mon code barre est un ?
# alors mon premier termes de paternes deviens un ?
# et ça casse tout, il faudrait que je dises que le premier terme de mon paterne ne peux pas vraiment être un '?'
# quelquechose qui dis que quand dans mon paterne j'ai un "?" qui apparait, je dois faire avec le premier terme modulo
# qui puisse marcher, et tester la boucle actuel, et sinon remplacer le "?" par le terme suivant modulo