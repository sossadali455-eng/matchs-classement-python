# matchs-classement-python
Script Python qui lit des équipes et leurs points depuis nombre.txt, enregistre les données sérialisées dans resultat.dat, génère des paires de matchs aléatoires dans prochainsMatchs.txt et classe les équipes selon leurs points.


# Générateur de matchs et classement (Dalidou)

Un script **Python** utilisant **NumPy**, **pickle** et **random** pour charger une liste d'équipes et de scores depuis `nombre.txt`, enregistrer les structures dans un fichier binaire `resultat.dat`, tirer au sort des adversaires distincts et écrire les prochains matchs dans `prochainsMatchs.txt`[cite: 14, 15].

## Fonctionnalités

* **Lecture et structuration (`remplirF2`) :** Lit chaque ligne au format `equipe#points` dans `nombre.txt` et crée des dictionnaires (`neq`, `nbp`, `rang`) stockés dans un tableau NumPy[cite: 14, 15].
* **Classement par points :** Compare `nbp` entre éléments adjacents pour mettre à jour la valeur `rang`[cite: 14].
* **Sérialisation binaire :** Sauvegarde les entrées dans `resultat.dat` à l'aide de `pickle.dump`[cite: 14].
* **Tirage de matchs (`remplir` & `distinct` / `remplirF`) :** Associe chaque équipe à un autre indice aléatoire différent d'elle-même et non déjà tiré, puis écrit les paires dans `prochainsMatchs.txt`[cite: 14].

## Fichiers du projet

* `dalidou.py` – Logique principale de lecture, classement, sérialisation `pickle` et génération des matchs[cite: 14].
* `nombre.txt` – Exemple de fichier d'entrée contenant des équipes et des points séparés par `#`[cite: 15].

## Exécution

1. Placez `dalidou.py` et `nombre.txt` dans le même dossier (avec `numpy` installé)[cite: 14, 15].
2. Lancez le script :
   ```bash
   python dalidou.py
   ```[cite: 14]
3. Consultez `resultat.dat` et `prochainsMatchs.txt` générés dans le répertoire[cite: 14].

## Points d'attention / Améliorations possibles

* La boucle de tri dans `remplirF2` échange uniquement `rang` et non la position des éléments dans `T1`, et la boucle de fin va jusqu'à `n` alors que `n` est incrémenté jusqu'à `len(lignes) + 1`[cite: 14].
* Le tirage aléatoire (`remplir`) suppose un nombre d'équipes compatible avec l'attribution de cibles distinctes sans boucle infinie et ne gère pas la parité des matchs aller-retour[cite: 14].
