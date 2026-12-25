# Projets Python

[![Tests](https://github.com/Btadel/Python/actions/workflows/tests.yml/badge.svg)](https://github.com/Btadel/Python/actions/workflows/tests.yml)

Trois projets en Python, réalisés dans le cadre de cours d'informatique à l'Université de Montréal. Aucune dépendance externe : seule la bibliothèque standard est utilisée.

## Boggle (`booglefinal.py`)

Le jeu de lettres Boggle, pour deux joueurs, dans la console.

- Grille de 4x4 ou 5x5 générée à partir des vrais dés du Boggle
- Chaque mot est vérifié par une recherche récursive (DFS) dans la grille : lettres adjacentes, diagonales comprises, sans réutiliser une case
- Points selon le barème officiel (3-4 lettres : 1 point, 5 : 2, 6 : 3, 7 : 5, 8 et plus : 11)
- Nombre de tours au choix et annonce du gagnant

```bash
python booglefinal.py
```

## Touché-coulé (`touche_coule_20260177.py`)

Bataille navale à deux joueurs, avec une grille 6x6 dessinée avec `turtle`. Chaque joueur doit trouver les 5 bateaux cachés de façon aléatoire en entrant des coordonnées (A à F, 1 à 6). Le premier qui coule les 5 bateaux gagne.

```bash
python touche_coule_20260177.py
```

## Café étudiant (`cafe-api/`)

Simulation en ligne de commande d'une API de commandes pour un café étudiant :

- Authentification par matricule et mot de passe (`comptes.csv`), avec des rôles `public`, `staff` et `admin`
- Menu hiérarchique en JSON (catégories, sous-catégories, items), parcouru récursivement
- Requêtes de style REST : `GET /api/menu/items`, `GET /api/menu/<categorie>/items`, `GET /api/menu/items/<id>`, `POST /api/commandes 1x2 3x1`
- Historique des commandes (`GET /api/commandes`, `GET /api/commandes/<id>`), réservé au personnel
- Commandes enregistrées dans `commandes.csv`, avec un calcul automatique du total

```bash
cd cafe-api/cafe-api
python cafe-api.py
```

Comptes de démonstration (fictifs) : `30000001` / `atPass_01` (public), `30000003` / `crPass_03` (staff).

## Tests

```bash
pip install pytest
pytest
```

## Prérequis

Python 3.8 ou plus récent. Touché-coulé utilise `turtle`, inclus avec Python mais qui demande un environnement graphique.
