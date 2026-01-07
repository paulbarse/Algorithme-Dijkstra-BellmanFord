import matplotlib.pyplot as plt
import numpy as np
from temps_dij import TempsDij
from temps_Bellman import TempsBF

#Calcul des temps
ns = list(range(2, 201))
times_dij = []
times_bf = []
for n in ns:
    t_dij = TempsDij(n, 1, 10)
    t_bf = TempsBF(n, 1, 10)
    times_dij.append(t_dij)
    times_bf.append(t_bf)

#Affichage log-log
plt.figure(figsize=(10,6))
plt.plot(np.log(ns), np.log(times_dij), label="Dijkstra log-log", marker='o')
plt.plot(np.log(ns), np.log(times_bf), label="Bellman-Ford log-log", marker='x')
plt.xlabel("log(n)")
plt.ylabel("log(Temps de calcul en seconde)")
plt.title("Temps de calcul (log-log) : Dijkstra Et Bellman-Ford")
plt.legend()
plt.grid(True)
plt.show()

#Estimation de la pente (exposant a)
coef_dij = np.polyfit(np.log(ns), np.log(times_dij), 1)
coef_bf = np.polyfit(np.log(ns), np.log(times_bf), 1)
print("Exposant estimé Dijkstra :", coef_dij[0])
print("Exposant estimé Bellman-Ford :", coef_bf[0])
