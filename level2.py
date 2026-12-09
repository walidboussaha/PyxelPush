def charger_niveau(chemin_fichier):
    with open(chemin_fichier, "r", encoding="utf-8") as fichier:
        return fichier.read().splitlines()


niveau = charger_niveau("niveau2.txt")
sol = [list(ligne) for ligne in niveau]
grille = [list(ligne) for ligne in niveau]
coups = 0

while True:
    for ligne in grille:
        print("".join(ligne))
    print("Coups :", coups)

    if all("$" not in ligne for ligne in grille):
        print("Niveau réussi !")
        break

    for y in range(len(grille)):
        for x in range(len(grille[y])):
            if grille[y][x] in "@+":
                joueur_y = y
                joueur_x = x

    touche = input("Déplacement (z/q/s/d, r pour recommencer, ou x pour quitter) : ").lower()
    if touche == "x":
        break
    if touche == "r":
        grille = [list(ligne) for ligne in niveau]
        coups = 0
        continue

    dy, dx = 0, 0
    if touche == "z":
        dy = -1
    elif touche == "s":
        dy = 1
    elif touche == "q":
        dx = -1
    elif touche == "d":
        dx = 1
    else:
        print("touche pas reconnue")
        continue

    cible_y = joueur_y + dy
    cible_x = joueur_x + dx

    if grille[cible_y][cible_x] == "#":
        continue

    if grille[cible_y][cible_x] in "$*":
        derriere_y = cible_y + dy
        derriere_x = cible_x + dx
        if grille[derriere_y][derriere_x] in "#$*":
            continue
        grille[derriere_y][derriere_x] = "*" if sol[derriere_y][derriere_x] == "." else "$"

    grille[joueur_y][joueur_x] = "." if sol[joueur_y][joueur_x] == "." else " "
    grille[cible_y][cible_x] = "+" if sol[cible_y][cible_x] == "." else "@"
    coups += 1