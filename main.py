import pyxel
from logique import deplacer, est_gagne

TAILLE = 16
HUD = 20

NIVEAUX = [
    [
        list("######"),
        list("#    #"),
        list("# @$.#"),
        list("#    #"),
        list("######"),
    ],
    [
        list("#######"),
        list("#  # .#"),
        list("# $ $.#"),
        list("#  @  #"),
        list("#######"),
    ],
]

COULEURS = {"#": 5, " ": 1, ".": 8, "$": 9, "*": 11, "@": 10, "+": 12}
TOUCHES = {
    pyxel.KEY_UP: "HAUT",
    pyxel.KEY_DOWN: "BAS",
    pyxel.KEY_LEFT: "GAUCHE",
    pyxel.KEY_RIGHT: "DROITE",
}


def charger(idx):
    try:
        import fichiers  # type: ignore
        return fichiers.charger_niveau(f"niveaux/niveau{idx + 1}.txt")
    except Exception:
        return [ligne[:] for ligne in NIVEAUX[idx]]


class Jeu:
    def __init__(self):
        self.idx = 0
        self.coups = 0
        self.fini = False
        self.grille = charger(0)
        w = max(max(len(g[0]) for g in NIVEAUX) * TAILLE, 160)
        h = max(len(g) for g in NIVEAUX) * TAILLE + HUD
        pyxel.init(w, h, title="Pyxel Push")
        pyxel.run(self.update, self.draw)

    def reset(self):
        self.idx = 0 if self.fini else self.idx
        self.coups = 0
        self.fini = False
        self.grille = charger(self.idx)

    def update(self):
        if pyxel.btnp(pyxel.KEY_ESCAPE):
            pyxel.quit()
        elif pyxel.btnp(pyxel.KEY_R):
            self.reset()
        elif not self.fini:
            for key, d in TOUCHES.items():
                if pyxel.btnp(key) and deplacer(self.grille, d):
                    self.coups += 1
                    if est_gagne(self.grille):
                        if self.idx + 1 < len(NIVEAUX):
                            self.idx += 1
                            self.coups = 0
                            self.grille = charger(self.idx)
                        else:
                            self.fini = True

    def draw(self):
        pyxel.cls(0)
        if self.fini:
            pyxel.text(10, 20, "VICTOIRE ! R: Rejouer | ESC: Quitter", 11)
            return
        for y, ligne in enumerate(self.grille):
            for x, c in enumerate(ligne):
                px, py = x * TAILLE, y * TAILLE
                pyxel.rect(px, py, TAILLE, TAILLE, COULEURS.get(c, 0))
                if c == ".":
                    pyxel.circ(px + 8, py + 8, 3, 7)
                elif c == "*":
                    pyxel.rectb(px + 2, py + 2, 12, 12, 7)
                elif c in ("@", "+"):
                    pyxel.circ(px + 8, py + 8, 5, 7)
        y_hud = len(self.grille) * TAILLE + 4
        pyxel.text(4, y_hud, f"NIV {self.idx + 1}/{len(NIVEAUX)}  COUPS: {self.coups}", 7)


if __name__ == "__main__":
    Jeu()