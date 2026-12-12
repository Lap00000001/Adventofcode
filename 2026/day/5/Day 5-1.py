#export

#état initial

#moteur d'opérations (chaque bouton est une transformation de l'état)

#exploration des séquances (1 pressions, 2 pressions, 3 pressions, dans chaque ordre)

#ensemble des résultats (eliminer les doublons, conserver les valeurs distincctes)

#résultat (somme des valeurs + print)





# Ca va être l'occasion d'explorer un nouveau concepte :
# les structures de données :
# buttons = [
#   {"name": "add_3","operation": ...},
#   {"name": "multiply_5","operation": ...}
#   {"name": "backspace","operation": ...},
# ]
#
# check aussi les fonctions comme objets, les dictionnaires (matrice ?), les fonctions de transformation, les ensembles (set),
# les parcours de séquences, éventuellement la programmation dynamique si l'exploration devient trop importante ?


# Petite enquete a coup de claude :
# Quel type pour l'écran : int ou str ? Certains boutons sont naturels en nombre (*, /), d'autres en texte (ajouter un chiffre,
# remplacer un chiffre). Tu peux choisir un seul type et convertir au besoin. Regarde ce que donnent int("03") et str(12) + str(3),
# et demande-toi si un état "0" à l'écran pose un problème avec le type que tu choisis.
# Comment mémoriser ce qu'on a déjà atteint ? C'est là que set devient utile : un ensemble ne garde que des valeurs distinctes,
# donc il fait ton « chaque nombre compté une seule fois » gratuitement.

# En Python, une fonction peut être rangée dans une liste ou un dictionnaire, puis appelée plus tard :
#
# def double(x):
#     return x * 2
#
# operations = {"double": double, "neg": lambda x: -x}
# print(operations["neg"](5))   # -5
#
# Ton problème est plus subtil : [*5] et [*11] sont la même famille de bouton, avec un paramètre différent. Il te faut
# donc des fonctions qui fabriquent des fonctions (on appelle ça une fermeture, ou closure) :
#
# def faire_ajout(k):
#     def ajout(x):
#         return x + k
#     return ajout
#
# plus3 = faire_ajout(3)
# print(plus3(10))   # 13
#
# Chaque appel à faire_ajout mémorise son propre k. Pour chacun de tes 6 types de boutons, tu écris une telle fabrique.
# Le parsing de l'input
#
# Le texte [*5] [bksp] [1->9] doit devenir une liste de fonctions. Les pistes :
#
# .split() découpe sur les espaces, puis .strip("[]") retire les crochets ;
# ensuite, startswith("*"), "->" in texte et texte.isdigit() te permettent d'identifier le type de bouton ;
# split("->") récupère A et B d'un coup, par déballage (a, b = ...).
#
# Un conseil : garde pour chaque bouton son nom et sa fonction, par exemple une liste de dictionnaires comme dans ta note,
# {"name": "*5", "operation": fonction}. Tu pourras alors afficher quels boutons mènent à chaque nombre, ce qui est très utile si la partie 2 le demande.

# Pour chaque niveau, tu appliques chaque bouton à chaque valeur du niveau précédent. Deux idées utiles :
#
# le nombre de pressions doit être un paramètre, pas un 3 écrit en dur : la partie 2 changera probablement ce chiffre, ou
# demandera un nombre minimal de pressions pour atteindre une cible ;
# si l'exploration explose, garde un set des valeurs déjà vues pour ne pas les redévelopper. Une valeur atteinte au niveau
# 1 donnera les mêmes successeurs au niveau 2 que si elle était atteinte au niveau 2, mais avec moins de pressions restantes,
# donc réfléchis bien avant de l'écarter (c'est une première idée de programmation dynamique). Si la partie 2 ne demande
# que « combien de pressions au minimum », la garder devient très naturel.

# Les pièges de l'énoncé à tester
#
# [A] sur 0 remplace au lieu d'ajouter ;
# [/A] arrondit vers le bas : regarde la différence entre / et //, y compris sur de petits nombres ;
# [oct] donne les chiffres de l'écriture octale, qu'on relit comme un nombre décimal. Regarde format(123, "o"), ou oct(123)
# et ce qu'il y a au début de la chaîne ;
# [bksp] sur un nombre à un chiffre donne 0.