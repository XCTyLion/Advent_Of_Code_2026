# Récupération des données du fichier texte
input_maze = open("Jour3/Jour3.txt", "r").read().splitlines()

# Initialisation de la variable pour compter le nombre de carrés
total_trees_square = 0

# Parcours du fichier pour compter le nombre de carrés formés par les arbres
for ligne in range(len(input_maze)):
    for col in range(len(input_maze[ligne])):

        # Si la case est un arbre, on vérifie s'il y a des arbres dans la ligne
        if input_maze[ligne][col] == "#":
            for k in range(1, min(len(input_maze) - ligne, len(input_maze[ligne]) - col)):
                if input_maze[ligne + k][col] == "#":

                    # Vérifie si les coins inféreurs sont aussi des arbres
                    if input_maze[ligne][col + k] == "#" and input_maze[ligne + k][col + k] == "#":
                        total_trees_square += 1


print(total_trees_square)