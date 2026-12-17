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


def effet_bouton(valeur, bouton):
    """Applique l'effet d'un bouton"""
    op = bouton[0]

    if op == "append":
        nb = bouton[1]
        return int(str(valeur) + str(nb)) if valeur != 0 else nb

    elif op == "multiply":
        return valeur * bouton[1]

    elif op == "divide":
        return valeur // bouton[1]

    elif op == "replace":
        a, b = bouton[1], bouton[2]
        return int(str(valeur).replace(str(a), str(b)))

    elif op == "o":
        return int(oct(valeur)[2:]) if valeur != 0 else 0

    else:
        return valeur // 10

# Ensemble des résultats distincts obtenus
# Initialisé sans opération
res = {0}
actuel = {0}

# Parcourt l'ensemble des résultats possibles avec 3 opérations
for i in range(3):

    # Ensemble des valeurs après opération
    next_values = set()

    # Calcule l'ensemble des valeurs obtenables avec chaque opération pour chaque valeur du niveau précédent
    # Parcourt les valeurs actuelles
    for value in actuel:

        # Parcourt les opérations possibles
        for bouton in boutons:

            # Applique l'opération et l'ajoute à l'ensemble des valeurs ayant subi i+1 opérations
            result = effet_bouton(value, bouton)
            next_values.add(result)

    # Met à jour l'ensemble des valeurs distinctes obtenues
    res.update(next_values)

    # Les prochaines valeurs auxquelles seront appliquées les opérations
    actuel = next_values

# Affiche la somme de toutes les valeurs distinctes trouvées
print(sum(res))