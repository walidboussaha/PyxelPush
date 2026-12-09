with open("niveau1.txt", "r", encoding="utf-8") as fichier:
    lignes = fichier.read().splitlines()

for ligne in lignes:
    print(len(ligne))