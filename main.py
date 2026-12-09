import pyxel
try:
    from logique import deplacer, est_gagne
except ImportError:
    deplacer = None
    est_gagne = None
TAILLE = 24
HUD_H = 28
NIVEAUX = ["niveaux/niveau1.txt", "niveaux/niveau2.txt", "niveaux/niveau3.txt"]
DIRS = {"haut": (-1, 0), "bas": (1, 0), "gauche": (0, -1), "droite": (0, 1)}
SCORES = "scores.txt"
def lire_scores():
    # Leaderboard : une ligne par niveau, format "numero_niveau meilleur_nombre_de_coups"
    scores = {}
    try:
        with open(SCORES, "r", encoding="utf-8") as f:
            for ligne in f.read().splitlines():
                morceaux = ligne.split()
                if len(morceaux) == 2:
                    scores[int(morceaux[0])] = int(morceaux[1])
    except FileNotFoundError:
        pass
    return scores
def sauver_score(numero, nb_coups):
    # On garde seulement le meilleur score (le plus petit nombre de coups)
    scores = lire_scores()
    if numero not in scores or nb_coups < scores[numero]:
        scores[numero] = nb_coups
        with open(SCORES, "w", encoding="utf-8") as f:
            for n in sorted(scores):
                f.write(f"{n} {scores[n]}\n")
def charger(fichier):
    with open(fichier, "r", encoding="utf-8") as f:
        return [list(ligne) for ligne in f.read().splitlines() if ligne.strip()]
def bouger_simple(grille, sol, dir_nom):
    dy, dx = DIRS[dir_nom]
    jy = jx = 0
    for y, ligne in enumerate(grille):
        for x, case in enumerate(ligne):
            if case in ("@", "+"):
                jy, jx = y, x

    ny, nx = jy + dy, jx + dx
    if grille[ny][nx] == "#":
        return False

    if grille[ny][nx] in ("$", "*"):
        by, bx = ny + dy, nx + dx
        if grille[by][bx] in ("#", "$", "*"):
            return False
        grille[by][bx] = "*" if sol[by][bx] == "." else "$"

    grille[jy][jx] = "." if sol[jy][jx] == "." else " "
    grille[ny][nx] = "+" if sol[ny][nx] == "." else "@"
    return True
def gagne_simple(grille):
    return all("$" not in ligne and "." not in ligne for ligne in grille)
niveaux = [charger(f) for f in NIVEAUX]
idx = 0
sol = [list(l) for l in niveaux[0]]
grille = [list(l) for l in niveaux[0]]
coups = 0
victoire = False
largeur = max(len(l) for g in niveaux for l in g) * TAILLE
hauteur = max(len(g) for g in niveaux) * TAILLE + HUD_H
def reset_niveau(nouvel_idx):
    global idx, sol, grille, coups, victoire
    idx = nouvel_idx % len(niveaux)
    sol = [list(l) for l in niveaux[idx]]
    grille = [list(l) for l in niveaux[idx]]
    coups = 0
    victoire = False
def update():
    global coups, victoire, grille

    if pyxel.btnp(pyxel.KEY_ESCAPE):
        pyxel.quit()
    if pyxel.btnp(pyxel.KEY_R):
        reset_niveau(idx)
        return
    if pyxel.btnp(pyxel.KEY_N) or (victoire and pyxel.btnp(pyxel.KEY_RETURN)):
        reset_niveau(idx + 1)
        return
    if victoire:
        return
    touche = None
    if pyxel.btnp(pyxel.KEY_UP) or pyxel.btnp(pyxel.KEY_Z):
        touche = "haut"
    elif pyxel.btnp(pyxel.KEY_DOWN) or pyxel.btnp(pyxel.KEY_S):
        touche = "bas"
    elif pyxel.btnp(pyxel.KEY_LEFT) or pyxel.btnp(pyxel.KEY_Q):
        touche = "gauche"
    elif pyxel.btnp(pyxel.KEY_RIGHT) or pyxel.btnp(pyxel.KEY_D):
        touche = "droite"
    if not touche:
        return
    avant = [list(l) for l in grille]
    a_bouge = bouger_simple(grille, sol, touche)
    if a_bouge:
        pyxel.play(0, 0)
        coups += 1
        victoire = est_gagne(grille) if est_gagne else gagne_simple(grille)
        if victoire:
            sauver_score(idx + 1, coups)
            pyxel.play(0, 3 if idx == len(niveaux) - 1 else 2)
    else:
        pyxel.play(0, 1)
def draw():
    pyxel.cls(1)
    pyxel.rect(0, 0, pyxel.width, HUD_H, 0)
    pyxel.text(8, 6, f"NIVEAU {idx + 1}/{len(niveaux)}   COUPS: {coups}", 7)
    pyxel.text(8, 17, "FLECHES/ZQSD: Bouger  R: Reset  N: Suivant", 6)
    record = lire_scores().get(idx + 1)
    pyxel.text(120, 6, f"RECORD: {record if record is not None else '-'}", 10)
    for y, ligne in enumerate(grille):
        for x, case in enumerate(ligne):
            px = x * TAILLE
            py = HUD_H + y * TAILLE
            pyxel.rect(px, py, TAILLE, TAILLE, 2 if sol[y][x] == "." else 1)
            if sol[y][x] == ".":
                pyxel.circ(px + TAILLE // 2, py + TAILLE // 2, 4, 10)
            if case == "#":
                pyxel.rect(px, py, TAILLE, TAILLE, 5)
            elif case == "$":
                pyxel.rect(px + 4, py + 4, TAILLE - 8, TAILLE - 8, 9)
            elif case == "*":
                pyxel.rect(px + 4, py + 4, TAILLE - 8, TAILLE - 8, 11)
            elif case in ("@", "+"):
                pyxel.circ(px + TAILLE // 2, py + TAILLE // 2, TAILLE // 2 - 4, 8)
    if victoire:
        pyxel.rect(12, pyxel.height // 2 - 14, pyxel.width - 24, 28, 0)
        pyxel.rectb(12, pyxel.height // 2 - 14, pyxel.width - 24, 28, 11)
        pyxel.text(20, pyxel.height // 2 - 8, "NIVEAU REUSSI !", 11)
        pyxel.text(20, pyxel.height // 2 + 2, "ENTREE: Niveau suivant", 7)
    if victoire and idx == len(niveaux) - 1:
        # Ecran de fin : dessine par-dessus le message de victoire du dernier niveau
        pyxel.rect(12, pyxel.height // 2 - 14, pyxel.width - 24, 28, 0)
        pyxel.rectb(12, pyxel.height // 2 - 14, pyxel.width - 24, 28, 10)
        pyxel.text(20, pyxel.height // 2 - 8, "JEU TERMINE ! BRAVO !", 10)
        pyxel.text(20, pyxel.height // 2 + 2, "ENTREE: Rejouer depuis le niveau 1", 7)
pyxel.init(largeur, hauteur, title="Pyxel Push")
# Sons : notes, timbre (p=pulse, s=carre, n=bruit), volume, effet (n=aucun, f=fondu), vitesse
pyxel.sounds[0].set("c3", "p", "3", "n", 5)                  # deplacement
pyxel.sounds[1].set("c1", "n", "4", "f", 8)                  # deplacement bloque
pyxel.sounds[2].set("c3e3g3c4", "p", "5", "n", 8)            # niveau reussi
pyxel.sounds[3].set("c3e3g3c4e4g4c4", "s", "6", "n", 10)    # jeu termine
pyxel.run(update, draw)