import matplotlib.pyplot as plt
from temps_dij import TempsDij
from temps_Bellman import TempsBF


ns = list(range(2, 201))
times_dij = []
times_bf = []

for n in ns:
    t_dij = TempsDij(n, 1, 10)
    t_bf = TempsBF(n, 1, 10)
    times_dij.append(t_dij)
    times_bf.append(t_bf)

plt.figure(figsize=(10,6))
plt.plot(ns, times_dij, label="Dijkstra", marker='o')
plt.plot(ns, times_bf, label="Bellman-Ford", marker='x')
plt.xlabel("Nombre de sommets n")
plt.ylabel("Temps de calcul en secondes")
plt.title("Temps de calcul : Dijkstra et Bellman-Ford")
plt.legend()
plt.grid(True)
plt.show()
