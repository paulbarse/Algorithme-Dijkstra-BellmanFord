# Comparaison d'Algorithmes de Plus Court Chemin (Dijkstra vs Bellman-Ford)

Ce projet implémente et compare deux algorithmes majeurs de recherche de plus court chemin dans un graphe : **Dijkstra** et **Bellman-Ford**. Il inclut également des générateurs de graphes aléatoires et des scripts pour mesurer les temps d'exécution.

## 📂 Structure du Projet

Le projet est organisé autour des scripts Python suivants :

* **Algorithmes** :
    * `dijkstra.py` : Implémentation de l'algorithme de Dijkstra (pour graphes à poids positifs).
    * `bellman_ford.py` : Implémentation de l'algorithme de Bellman-Ford (gère les poids négatifs et détecte les cycles absorbants), optimisé avec un parcours en largeur (BFS).

* **Génération de Graphes** :
    * `graphe.py` : Contient les fonctions `graphe` et `graphe2` utilisant **NumPy** pour générer des matrices d'adjacence aléatoires.

* **Tests de Performance** :
    * `temps_dij.py` : Mesure le temps d'exécution de Dijkstra sur des graphes générés.
    * `temps_Bellman.py` : Mesure le temps d'exécution de Bellman-Ford.

* **Analyses (fichiers supplémentaires)** :
    * `meme_graphe.py`, `polynomiale_exposant_a.py`, `P_Fixée.py`, `P_N.py` : Scripts probables pour des analyses de complexité spécifiques (exposant polynomial, p fixé, N variable).

## 🚀 Fonctionnalités

1.  **Génération de graphes** : Création de matrices d'adjacence pondérées avec densité et plages de poids configurables.
2.  **Calcul de distances** :
    * **Dijkstra** : Retourne la liste des distances minimales depuis un sommet source.
    * **Bellman-Ford** : Retourne les distances, les chemins, ou détecte la présence de cycles de poids négatif.
3.  **Benchmarking** : Comparaison des temps d'exécution (`time.perf_counter`) entre les deux approches selon la taille du graphe.

## 🛠️ Prérequis

Pour exécuter ce projet, vous avez besoin de :

* **Python 3.x**
* La bibliothèque **NumPy** pour la gestion des matrices.

Installation de NumPy si nécessaire :
```bash
pip install numpy