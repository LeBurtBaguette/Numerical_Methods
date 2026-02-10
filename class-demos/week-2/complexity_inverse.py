# complexity_inverse.py

import numpy as np
import time
import matplotlib.pyplot as plt

N = [10,20,50,100,200,500,1000,2000,5000]

t_inv = []
for n in N:
    print(f'Working on size {n=}')
    A = np.random.random((n,n))
    start = time.time()
    Ainv = np.linalg.inv(A)
    t_inv.append(time.time() - start)

print(t_inv)
plt.loglog(N,t_inv,'-o')
plt.xlabel('Matrix size N')
plt.ylabel('Time to inv [s]')
plt.show()