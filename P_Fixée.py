import matplotlib.pyplot as plt
import numpy as np
from temps_dij import TempsDij
from temps_Bellman import TempsBF
from graphe import graphe2

# Choisis une valeur de p fixe, ex : 0.5
p = 0.5
ns = list(range(2, 101))
times_dij = []
times_bf = []

for n in ns:
    mat = graphe2(n, p, 1, 10)
    t_dij = TempsDij(n, 1, 10, graphe_gen=graphe2, p=p)
    t_bf = TempsBF(n, 1, 10, graphe_gen=graphe2, p=p)
    times_dij.append(t_dij)
    times_bf.append(t_bf)

plt.figure(figsize=(10,6))
plt.plot(ns, times_dij, label=f"Dijkstra p={p}")
plt.plot(ns, times_bf, label=f"Bellman-Ford p={p}")
plt.xlabel("n")
plt.ylabel("Temps de calcul (s)")
plt.title(f"Temps de calcul pour p fixé ({p})")
plt.legend()
plt.grid(True)
plt.show()
