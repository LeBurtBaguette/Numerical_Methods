# testelim.py
"""
Test the elimination and back substitution functions.
"""

import numpy as np
from nm.linear import gauss_elim,backwardsub

A = np.random.rand(3,3)
b = np.random.rand(3)
x_np  = np.linalg.solve(A,b)

A1,b1 = gauss_elim(A.copy(),b.copy(), pivot=False)
A2,b2 = gauss_elim(A.copy(),b.copy(), pivot=True)
A3,b3 = gauss_elim(A.copy(),b.copy(), pivot=True,vectorized=True)
A4,b4 = gauss_elim(A.copy(),b.copy(), pivot=False,vectorized=True)

x1 = backwardsub(A1,b1,True)
x2 = backwardsub(A2,b2)
x3 = backwardsub(A3,b3)
x4 = backwardsub(A4,b4)
print(f'Numpy solution: \n{x_np=}')
print(f'Basic elimination/backsub: \n{x1=}')
print(f'Basic elimination/pivot/backsub: \n{x2=}')
print(f'Vectorised elimination/backsub: \n{x3=}')
print(f'Vectorised elimination/pivot/backsub: \n{x4=}')