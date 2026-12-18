from collections import deque
from math import isqrt

# Récupération des données du fichier texte
input_number = open("Jour6/Jour6.txt").read().splitlines()

# Graphe de tous les points avec les connexions
graphe = {}

# Parcourt les lignes du fichier texte
for ligne in input_number:

    # Récupère le noeud et ses voisins
    noeud, voisins = ligne.strip().split("-")
    voisins = voisins.split(",")

    # Vérifie si le noeud existe déjà dans le graphe
    if noeud not in graphe.keys():
        graphe[noeud] = []

    # Parcourt les voisins du noeud
    for voisin in voisins:
        
        # Création du noeud voisin
        if voisin not in graphe.keys():
            graphe[voisin] = []

        # Ajoute la connexion entre les deux noeuds dans le graphe
        graphe[noeud].append(voisin)
        graphe[voisin].append(noeud)


def bfs(debut):
    """
    Calcule la distance d'un point entre tous les noeuds du graphe
    """
    # Dictionnaire des distances du noeud avec le reste des noeuds du graphe
    distances = {debut: 0}

    # File des noeuds à visiter
    queue = deque([debut])

    # Tant que la file n'est pas vide
    while queue:
        noeud = queue.popleft()

        # Parcours des voisins du noeud actuel
        for voisin in graphe[noeud]:

            # On ajoute la distance avec le noeud principal au dictionnaire des distances
            if voisin not in distances:
                distances[voisin] = distances[noeud] + 1
                queue.append(voisin)

    return distances

# Initialisation des variables
nb_noeud = len(graphe)
cote = isqrt(nb_noeud)
N = cote - 1

coins = [noeud for noeud in graphe if len(graphe[noeud]) == 2]

coin_distances = {coin: bfs(coin) for coin in coins}

c1,c2,c3 = coins[0], coins[1], coins[2]
positions = {}

for noeud in graphe:
    d1 = coin_distances[c1][noeud]
    d2 = coin_distances[c2][noeud]
    d3 = coin_distances[c3][noeud]
    # Reconstruction des coordonnées dans un repère arbitraire de la grille
    ligne = (d1 + d2 - N) // 2
    col = (d1 + d3 - N) // 2
    positions[noeud] = (ligne, col)


references = {
    "1": (47, 30),
    "2": (29, 59),
    "3": (56, 35)
}

def transforme(ligne, col, orientation):
    transformations = [
        (ligne, col),
        (ligne, -col),
        (-ligne, col),
        (-ligne, -col),
        (col, ligne),
        (col, -ligne),
        (-col, ligne),
        (-col, -ligne)
    ]

    return transformations[orientation]


# On utilise le premier point de référence pour calculer la translation
valide_orientations = []

for orientation in range(8):
    r1, c1 = positions["1"]
    x1, y1 = transforme(r1, c1, orientation)
    # Translation nécessaire pour placer la lumière 1 à (47, 30).
    offset_x = references["1"][0] - x1
    offset_y = references["1"][1] - y1


ligne, col = positions["2026"]
x, y = transforme(ligne, col, orientation)
print(x + offset_x, y + offset_y)
