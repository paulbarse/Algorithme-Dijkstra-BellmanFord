import numpy as np
import random


def graphe (n,a,b):
    M = np.random.choice([0, 1], (n,n), p=[0.5, 0.5])#contient, taille, pourcentage
    M = M.astype('float64')
    for i in range(n):
        for j in range(n):
            if M[i][j] == 1:
                M[i][j] = random.randint(a, b)
            else:
                M[i][j] = float('inf')
    return M

M = graphe(5,1,4)

def graphe2 (n,pr,a,b):
    M = np.random.choice([0, 1], (n,n), p=[1-pr, pr])
    M = M.astype('float64')
    for i in range(n):
        for j in range(n):
            if M[i][j] == 1:
                M[i][j] = random.randint(a, b)
            else:
                M[i][j] = float('inf')
    return M

M2 = graphe2(5,1,1,4)