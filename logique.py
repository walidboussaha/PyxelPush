def trouver_joueur(grille):
    for i in range(len(grille)):
        for j in range(len(grille[i])):
            if grille[i][j] in ["@", "+"]:
                return (i, j)


def est_gagne(grille):
    for i in range(len(grille)):
        for j in range(len(grille[i])):
            if grille[i][j] in [".", "+"]:
                return False
    return True


def deplacer(grille, direction):
    position = trouver_joueur(grille)
    if position is None:
        return False
    l, c = position
    dl, dc = 0, 0
    if direction == "HAUT":
        dl = -1
    elif direction == "BAS":
        dl = 1
    elif direction == "GAUCHE":
        dc = -1
    elif direction == "DROITE":
        dc = 1

    nl, nc = l + dl, c + dc
    case_suivante = grille[nl][nc]

    if case_suivante == "#":
        return False
    elif case_suivante in ["$", "*"]:
        nnl, nnc = nl + dl, nc + dc
        case_derriere = grille[nnl][nnc]
        if case_derriere in ["#", "$", "*"]:
            return False
        if case_derriere == ".":
            grille[nnl][nnc] = "*"
        else:
            grille[nnl][nnc] = "$"

    if case_suivante in [".", "*"]:
        grille[nl][nc] = "+"
    else:
        grille[nl][nc] = "@"

    if grille[l][c] == "+":
        grille[l][c] = "."
    else:
        grille[l][c] = " "

    return True


if __name__ == "__main__":
    grille_test = [
        ["#", "#", "#", "#", "#"],
        ["#", "@", "$", ".", "#"],
        ["#", "#", "#", "#", "#"]
    ]
    print("Position joueur :", trouver_joueur(grille_test))
    print("Gagné avant ?", est_gagne(grille_test))
    print("Déplacement droite :", deplacer(grille_test, "DROITE"))
    print("Gagné après ?", est_gagne(grille_test))