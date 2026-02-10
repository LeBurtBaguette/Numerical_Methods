# tryout_ge.py

from demo_gauss_elim import gauss_elimination, backwardsub

import numpy as np

M = np.array([0,9,5,2,6,7,1,3,6,4,3,5,2,6,2,1]).reshape(4,4)
b = np.array([7,4,10,1])

print(f'{M=}, {b=}')

Mprime,bprime = gauss_elimination(M,b)
x = backwardsub(Mprime,bprime)
print(f'{x=}')
