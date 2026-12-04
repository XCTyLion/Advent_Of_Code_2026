# Récupération des données du fichier texte
input_maze = open("Jour3/Jour3.txt", "r").read().splitlines()

# Dimensions de la grille
height = len(input_maze)
width = len(input_maze[0])

# Récupération des coordonnées des arbres
trees = [(row, col) for row in range(height) for col in range(width) if input_maze[row][col] == "#"]
tree_set = set(trees)

# Création d'un ensemble pour stocker les carrés uniques
squares = set()

# Parcours de toutes les paires d'arbres pour trouver les carrés
for i, j in trees:
    for k, l in trees:

        # Même arbre, on ne peut pas former un carré
        if (k, l) == (i, j):
            continue

        # Différence des coordonnées pour déterminer la direction du carré
        ligne = k - i
        col = l - j

        # Vérifie si les coins opposés sont également des arbres
        for row_perpendicular, col_perpendicular in ((-col, ligne),(col, -ligne)):
            if (i + row_perpendicular, j + col_perpendicular) in tree_set and (k + row_perpendicular, l + col_perpendicular) in tree_set:
                # Ajout du carré
                corners = tuple(sorted((
                    (i, j),
                    (k, l),
                    (i + row_perpendicular, j + col_perpendicular),
                    (k + row_perpendicular, l + col_perpendicular),
                )))
                squares.add(corners)

# Affiche le nombre de carré uniques
print(len(squares))