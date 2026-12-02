import math
from pathlib import Path
from collections import Counter
liste = list(map(int, (Path(__file__).parent / "input.txt").read_text().splitlines()))
choix = input("Les plus nombreux (+) ou les moins nombreux (-) ? ")
while choix not in ["+", "-"]:
    choix = input("Réponse invalide. Réponds par + ou - : ")
nb = input("Combien d'éléments ? ")
while not str.isdigit(nb):
    nb = input("Réponse invalide. Réponds avec un nombre ! ")
nb=int(nb)
classementplus = Counter(liste).most_common(nb)
classementmoins = Counter(liste).most_common()[:-nb-1:-1]
if choix == "+":
    classement = classementplus
elif choix == "-":
    classement = classementmoins
print(math.prod(x[0] for x in classement))