#Import du fichier
from pathlib import Path

fichier_cible = Path(__file__).parent/'input.txt'

with open(fichier_cible, 'r') as file1:
    contenu = file1.read()
    listeSTR = contenu.splitlines()
    for i in range(len(listeSTR)):
        listeSTR[i]=int(listeSTR[i])

#Traitement des données


#Analyse d'occurences

