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
