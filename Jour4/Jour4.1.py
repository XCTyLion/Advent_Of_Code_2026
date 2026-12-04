# Récupération des données du fichier texte
input_number = open("Jour4/Jour4.txt", "r").read().split()

def min_instructions(codebarre):
    """
    Fonction qui calcule le nombre minimum d'instructions pour un code barre donné.
    """
    n = len(codebarre)

    # Test toutes les longueurs possibles de séquence
    for p in range(1, n + 1):
        compatible = True

        # Cherche les couleurs aux positions répétées
        for i in range(n):
            for j in range(i + p, n, p):

                # Si les deux positions sont des couleurs différentes, alors la séquence n'est pas compatible
                if codebarre[i] != '?' and codebarre[j] != '?':
                    if codebarre[i] != codebarre[j]:
                        compatible = False
                        break

            if not compatible:
                break

        # Si la séquence fonctionne, on retourne la longueur de la séquence
        if compatible:
            return p

    return n

res = 0

# Parcours des codes barres 
for codebarre in input_number:
    res += min_instructions(codebarre)

print(res)