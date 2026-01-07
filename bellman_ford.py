def arcs_par_parcours_largeur(graphe, depart):
    """Retourne la liste des arcs atteignables depuis le sommet de départ via BFS"""
    nombre_sommets = len(graphe)
    visites = [False] * nombre_sommets
    file = [depart]
    visites[depart] = True
    arcs = []

    while file:
        sommet_actuel = file.pop(0)
        for voisin in range(nombre_sommets):
            if graphe[sommet_actuel][voisin] != float('inf') and not visites[voisin]:
                visites[voisin] = True
                file.append(voisin)
            if graphe[sommet_actuel][voisin] != float('inf'):
                arcs.append((sommet_actuel, voisin))

    return arcs

def Bellman_Ford(graphe, depart):
    """Algorithme de Bellman-Ford adapté pour une matrice d’adjacence NumPy"""
    n = len(graphe)
    distance = [float('inf')] * n
    predecesseur = [None] * n

    distance[depart] = 0
    predecesseur[depart] = depart

    # Liste ordonnée des arcs à partir du parcours en largeur
    arcs = arcs_par_parcours_largeur(graphe, depart)

    # Phase d’itérations (relaxation)
    for i in range(n - 1):
        modifie = False
        for u, v in arcs:
            if distance[u] + graphe[u][v] < distance[v]:
                distance[v] = distance[u] + graphe[u][v]
                predecesseur[v] = u
                modifie = True
        if not modifie:
            break

    # Vérification de l’existence de cycles négatifs atteignables
    for u, v in arcs:
        if distance[u] + graphe[u][v] < distance[v]:
            return "Pas de plus court chemin : présence d’un cycle de poids négatif."

    # Résultats pour tous les sommets
    resultats = []
    for sommet in range(n):
        if sommet == depart:
            continue
        if distance[sommet] == float('inf'):
            resultats.append((sommet, "sommet non joignable depuis d"))
        else:
            chemin = []
            courant = sommet
            while courant != depart:
                chemin.append(courant)
                courant = predecesseur[courant]
            chemin.append(depart)
            chemin.reverse()
            resultats.append((sommet, f"distance = {distance[sommet]}", f"chemin = {chemin}"))
            
    print(resultats)
    return resultats
