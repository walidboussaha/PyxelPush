from touches import lire_touche


def charger_niveau(chemin_fichier):
    with open(chemin_fichier, "r", encoding="utf-8") as fichier:
        return fichier.read().splitlines()


niveau_2 = charger_niveau("niveaux/niveau2.txt")
sol = [list(ligne) for ligne in niveau_2]
grille = [list(ligne) for ligne in niveau_2]
coups = 0

while True:
    for ligne in grille:
        print("".join(ligne))
    print("Coups :", coups)

    if all("$" not in ligne for ligne in grille):
        print("Niveau réussi !")
        break

    joueur_y = 0
    joueur_x = 0
    for y in range(len(grille)):
        for x in range(len(grille[y])):
            if grille[y][x] in "@+":
                joueur_y = y
                joueur_x = x

    print("Flèches pour bouger (r pour recommencer, x pour quitter)")
    touche = lire_touche()
    if touche == "x":
        break
    if touche == "r":
        grille = [list(ligne) for ligne in niveau_2]
        coups = 0
        continue

    dy, dx = 0, 0
    if touche == "haut":
        dy = -1
    elif touche == "bas":
        dy = 1
    elif touche == "gauche":
        dx = -1
    elif touche == "droite":
        dx = 1
    else:
        print("Touche non reconnue.")
        continue

    ny, nx = joueur_y + dy, joueur_x + dx
    if grille[ny][nx] == "#":
        continue

    if grille[ny][nx] in "$*":
        by, bx = ny + dy, nx + dx
        if grille[by][bx] in "#$*":
            continue
        grille[by][bx] = "*" if sol[by][bx] == "." else "$"

    grille[joueur_y][joueur_x] = "." if sol[joueur_y][joueur_x] == "." else " "
    grille[ny][nx] = "+" if sol[ny][nx] == "." else "@"
    coups += 1