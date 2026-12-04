# Récupération des données du fichier texte
programme = open("Jour2/Jour2.txt", "r").read()

# Dictionnaire d'attribution des couleurs à leur place dans le motif "roygbv"
dico = {
    "r" : 0,
    "o" : 1,
    "y" : 2,
    "g" : 3,
    "b" : 4,
    "v" : 5
}

# Initialisation du résultat avec la valeur de la première couleur, sauf si c'est "r" (rouge), auquel cas on commence à 6
res = dico[programme[0]] if programme[0] != "r" else 6

# Parcours du programme pour calculer la distance totale entre chaque couleur
for i in range(len(programme) -1):
    res += ((dico[programme[i+1]] - dico[programme[i]] -1 ) % 6) + 1

print(res)