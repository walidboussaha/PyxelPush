# Pyxel Push

Projet B1 – La Plateforme : un jeu de type **Sokoban** en Python avec la librairie **Pyxel**.

## Composition du groupe

- Walid
- Othman
- Kholmess

<!-- À compléter : noms de famille et rôle de chacun -->

## Description

Le joueur est un manutentionnaire qui doit pousser toutes les caisses sur les cibles.
Il se déplace d'une case à la fois dans les 4 directions, ne traverse pas les murs,
ne peut pas tirer une caisse ni en pousser deux à la fois.
Un déplacement réussi compte un coup, un déplacement bloqué ne compte pas.
Un niveau est réussi quand toutes les cibles sont couvertes par une caisse.

Le jeu contient 3 niveaux qui s'enchaînent du plus simple au plus complexe.
Le meilleur score (le moins de coups) de chaque niveau est enregistré dans `scores.txt`.

## Lancer le jeu

```bash
python -m venv .venv
source .venv/bin/activate        # fish : source .venv/bin/activate.fish  /  Windows : .venv\Scripts\activate
pip install pyxel
python main.py
```

Version console (prototype, un fichier par niveau) : `python niveau1.py`, `python niveau2.py`, `python niveau3.py`.

## Commandes

| Touche | Action |
|---|---|
| Flèches ou Z Q S D | Se déplacer / pousser une caisse |
| R | Recommencer le niveau |
| N | Passer au niveau suivant |
| Entrée | Niveau suivant après une victoire |
| Échap | Quitter le jeu |

## Les niveaux (fichiers .txt)

Les niveaux sont dans `niveau1.txt`, `niveau2.txt`, `niveau3.txt`, au format standard Sokoban :

| Caractère | Signification |
|---|---|
| `#` | Mur |
| (espace) | Sol |
| `.` | Cible |
| `$` | Caisse |
| `*` | Caisse sur une cible |
| `@` | Joueur |
| `+` | Joueur sur une cible |

## Représentation interne

Chaque niveau est lu ligne par ligne et transformé en **liste de listes de caractères**
(`grille[y][x]`) : une liste par ligne, un caractère par case.
On garde deux copies :

- `sol` : le niveau d'origine, qui ne change jamais. Il sert à savoir où sont les cibles,
  pour remettre un `.` quand le joueur ou une caisse quitte une cible.
- `grille` : l'état actuel du jeu, modifié à chaque déplacement.

Pourquoi ce choix : c'est la même forme que le fichier .txt, donc la lecture est directe,
l'accès à une case est simple (`grille[y][x]`), et on peut modifier une case (contrairement
à une chaîne de caractères). Pour recommencer, il suffit de recopier le niveau d'origine.

Les meilleurs scores sont stockés dans `scores.txt`, une ligne par niveau : `numero coups`.

## Rendu visuel (couleurs Pyxel)

| Élément | Dessin | Couleur |
|---|---|---|
| Sol | carré | 1 (bleu foncé) |
| Mur | carré | 5 (bleu gris) |
| Cible | case 2 + petit rond | 2 (violet) + 10 (jaune) |
| Caisse | carré | 9 (orange) |
| Caisse sur cible | carré | 11 (vert) |
| Joueur | rond | 8 (rose/rouge) |

## Architecture

- `main.py` : jeu Pyxel (chargement des niveaux, `update()` pour la logique, `draw()` pour l'affichage, leaderboard)
- `logique.py` : fonctions de règles (`trouver_joueur`, `deplacer`, `est_gagne`)
- `touches.py` : lecture des touches clavier pour la version console
- `niveau1.py`, `niveau2.py`, `niveau3.py` : version console du jeu
- `niveau1.txt`, `niveau2.txt`, `niveau3.txt` : les niveaux
- `scores.txt` : créé automatiquement, meilleurs scores
