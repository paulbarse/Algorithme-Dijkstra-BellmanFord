import matplotlib.pyplot as plt
import numpy as np
from temps_dij import TempsDij
from temps_Bellman import TempsBF
from graphe import graphe2



ns = list(range(2, 101))
times_dij = []
times_bf = []

for n in ns:
    p = 1/n
    mat = graphe2(n, p, 1, 10)
    t_dij = TempsDij(n, 1, 10, graphe_gen=graphe2, p=p)
    t_bf = TempsBF(n, 1, 10, graphe_gen=graphe2, p=p)
    times_dij.append(t_dij)
    times_bf.append(t_bf)

plt.figure(figsize=(10,6))
plt.plot(ns, times_dij, label="Dijkstra p=1/n")
plt.plot(ns, times_bf, label="Bellman-Ford p=1/n")
plt.xlabel("n")
plt.ylabel("Temps de calcul (s)")
plt.title("Temps de calcul pour p = 1/n (sparse)")
plt.legend()
plt.grid(True)
plt.show()
