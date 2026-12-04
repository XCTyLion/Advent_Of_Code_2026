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

# Dictionnaire pour compter les occurrences de chaque couleur dans le programme
dico_rec = {
    "r" : 0,
    "o" : 0,
    "y" : 0,
    "g" : 0,
    "b" : 0,
    "v" : 0
}

# Compte les occurences
for i in range(len(programme)):
    dico_rec[programme[i]] += 1

# Création de la séquence arrangée
sequence_arrangee = ""

# On récupère les clés du dictionnaire et on enlève la première (r)
key = list(dico.keys())
key.pop(0)

# Ajoute la couleur "r" en premier (puisqu'elle est la plus éloignée dans le motif)
sequence_arrangee += dico_rec["r"] * "r"

# On parcours les occurences dans le sens inverse du motif
for k in range(len(key) - 1, -1, -1):
    sequence_arrangee += key[k] * dico_rec[key[k]]

# Calcul de la distance totale pour la séquence arrangée
def get_distance(programme):
    total = dico[programme[0]] if programme[0] != "r" else 6
    for i in range(len(programme) -1):
        total += ((dico[programme[i+1]] - dico[programme[i]] - 1 ) % 6) + 1

    return total

print(get_distance(sequence_arrangee))