from collections import deque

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


# Recherche du centre
meilleur_noeud = None
meilleur_distance = float("inf")

# Parcours des noeuds du graphe
for noeud in graphe:
    distances = bfs(noeud)
    max_distance = max(distances.values())

    # On garde le noeud ayant la distance maximale avec un autre noeud la plus faible
    if max_distance < meilleur_distance:
        meilleur_distance = max_distance
        meilleur_noeud = noeud

print("Lumière centrale :", meilleur_noeud)