from collections import deque

# Récupération des données du fichier texte
input_number = open("Jour5/Jour5.txt", "r").read().split(" ")

# Transforme l'entrée en tuple avec les instructions
boutons = []

for i in range(len(input_number)):

    if input_number[i][1] == "/":
        boutons.append(("divide", int(input_number[i][2])))

    elif input_number[i][1] == "*":
        boutons.append(("multiply", int(input_number[i][2])))

    elif input_number[i][2] == "-":
        boutons.append(("replace", int(input_number[i][1]), int(input_number[i][4])))

    elif input_number[i][1] == "o":
        boutons.append(("oct"))

    elif input_number[i][1] == "b":
        boutons.append(("bksp"))

    else:
        boutons.append(("append", int(input_number[i][1])))

def apply_bouton(valeur, bouton):
    """Applique l'effet d'un bouton"""
    op = bouton[0]

    if op == "append":
        nb = bouton[1]
        res = int(str(valeur) + str(nb)) if valeur != 0 else nb

    elif op == "multiply":
        res = valeur * bouton[1]

    elif op == "divide":
        res = valeur // bouton[1]

    elif op == "replace":
        a, b = bouton[1], bouton[2]
        res = int(str(valeur).replace(str(a), str(b)))

    elif op == "o":
        res = int(oct(valeur)[2:]) if valeur != 0 else 0

    else:
        res = valeur // 10

    # Si le nombre contient plus de 4 chiffres, on garde la valeur initiale
    if res > 9999:
        return valeur

    return res


# Ensemble des résultats distincts obtenus
# Initialisé sans aucune opération
visitee = {0}
queue = deque([0])

# Parcourt toutes les nouvelles valeurs
while queue:
    valeur = queue.popleft()

    # Parcourt les opérations possibles
    for bouton in boutons:
        nouvelle_valeur = apply_bouton(valeur, bouton)

        # On ajoute la nouvelle valeur à l'ensemble des valeurs et à la file
        if nouvelle_valeur not in visitee:
            visitee.add(nouvelle_valeur)
            queue.append(nouvelle_valeur)

# Affiche la somme de toutes les valeurs distinctes trouvées
print(sum(visitee))