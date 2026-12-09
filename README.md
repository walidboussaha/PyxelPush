# Pyxel Push

Projet B1 – La Plateforme : un jeu de type **Sokoban** en Python avec la librairie **Pyxel**.

## Composition du groupe

| Membre | Rôle |
|---|---|
| **Walid Boussaha** | Règles du jeu (`logique.py`) : déplacement, poussée des caisses, détection de la victoire |
| **Othman Madani Mezzi** | Niveaux `.txt` et prototype console (`console/`) |
| **Kholmess Agniboua-Urbani** | Jeu graphique Pyxel (`main.py`) : boucle `update()` / `draw()`, affichage, touches |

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

Version console (prototype, un fichier par niveau), à lancer depuis la racine du projet :

```bash
python console/niveau1.py
```

(remplacer `niveau1` par `niveau2` ou `niveau3`)

> Toujours lancer les commandes depuis le dossier `PyxelPush/` : les chemins des niveaux sont relatifs à ce dossier.

## Commandes

| Touche | Action |
|---|---|
| Flèches ou Z Q S D | Se déplacer / pousser une caisse |
| R | Recommencer le niveau |
| N | Passer au niveau suivant |
| Entrée | Niveau suivant après une victoire |
| Échap | Quitter le jeu |

## Les niveaux (fichiers .txt)

Les niveaux sont dans le dossier `niveaux/` (`niveau1.txt`, `niveau2.txt`, `niveau3.txt`), au format standard Sokoban :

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

## Sons

| Son | Quand |
|---|---|
| Note courte | Déplacement réussi |
| Bruit grave | Déplacement bloqué (mur ou caisse bloquée) |
| Arpège do-mi-sol-do | Niveau réussi |
| Mélodie plus longue | Jeu terminé (après le niveau 3) |

Après le dernier niveau, un écran « JEU TERMINÉ » s'affiche ; Entrée relance le niveau 1.

## Architecture

```
PyxelPush/
├── main.py           # Jeu Pyxel : chargement des niveaux, update() (logique), draw() (affichage), leaderboard
├── logique.py        # Règles du jeu : trouver_joueur, deplacer, est_gagne
├── niveaux/          # Les niveaux au format Sokoban
│   ├── niveau1.txt
│   ├── niveau2.txt
│   └── niveau3.txt
├── console/          # Prototype du jeu en console (première étape du projet)
│   ├── niveau1.py
│   ├── niveau2.py
│   ├── niveau3.py
│   └── touches.py    # Lecture des touches clavier en console
├── scores.txt        # Créé automatiquement : meilleurs scores (non versionné)
└── README.md
```

## Organisation Git

Chaque membre a travaillé sur sa propre branche, puis tout a été fusionné dans `main` :

| Branche | Contenu |
|---|---|
| `walid` | Règles du jeu (`logique.py`) |
| `othman` | Niveaux `.txt` et version console |
| `kholmess` | Jeu Pyxel (`main.py`) |
| `main` | Version finale assemblée |
