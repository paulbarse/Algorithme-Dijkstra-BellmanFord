def dijkstra(m, d):
    n = m.shape[0]#Taille matrice
    dist = [float('inf')] * n#distance minimal de tout les sommet depuis le point de démarage (0=a , 1=b, 2=c ...)
    dist[d] = 0#la ou on commence (initialisation)
    visited = [False] * n#sommet visité
    lAct = d

    for k in range(n):
        visited[lAct] = True
        for v in range(n):
            if not visited[v] and m[lAct][v] != float('inf'):
                if dist[lAct] + m[lAct][v] < dist[v]:
                    dist[v] = dist[lAct] + m[lAct][v]
        # Trouver le prochain sommet à traiter
        min_dist = float('inf')
        next_node = -1
        for i in range(n):
            if not visited[i] and dist[i] < min_dist:
                min_dist = dist[i]
                next_node = i
        if next_node == -1:
            break  # plus de sommet atteignable
        lAct = next_node

    print("Distances :", dist)
    return dist