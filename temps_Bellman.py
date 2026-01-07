"""import time
from graphe import graphe
from bellman_ford import Bellman_Ford

def TempsBF(n, a, b):
    mat = graphe(n, a, b)
    t0 = time.perf_counter()
    Bellman_Ford(mat, 0)
    t1 = time.perf_counter()
    return t1 - t0

print(TempsBF(1455, 148, 515))"""

def TempsBF(n, a, b, graphe_gen=None, p=None):
    if graphe_gen is not None and p is not None:
        mat = graphe_gen(n, p, a, b)
    else:
        from graphe import graphe
        mat = graphe(n, a, b)
    import time
    from bellman_ford import Bellman_Ford
    t0 = time.perf_counter()
    Bellman_Ford(mat, 0)
    t1 = time.perf_counter()
    return t1 - t0
