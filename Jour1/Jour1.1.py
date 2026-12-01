# Récupération des données du fichier texte
input_number = open("Jour1/Jour1.txt", "r").read().splitlines()

# Dictionnaire pour compter les occurrences de chaque nombre
dico_occurrences = dict() 

# Parcours du fichier pour compter les occurrences
for i in range(len(input_number)):
    if input_number[i] in dico_occurrences:
        dico_occurrences[input_number[i]] += 1
    else:
        dico_occurrences[input_number[i]] = 1

# Récupération des 3 plus grandes occurrences
maxi = sorted(dico_occurrences.values())[-3:]

# Calcul du produit des nombres ayant les 3 plus grandes occurrences
res = 1 
for value in dico_occurrences.keys():
    if dico_occurrences[value] in maxi:
        res *= int(value)

print(res)