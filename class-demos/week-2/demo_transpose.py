import numpy as np

M = np.array([1,1,1,2,1,3,3,1,6]).reshape(3,3)
Mdet = np.linalg.det(M)
A = np.array([3, -3, -1, -5, 3, 2, 2, -1 , -1]).reshape(3,3)
print(f'{A=}')
print(f'{A.T=}')
Minv = 1/Mdet * A.T
print(f'{Minv=}')
b = np.array([4,7,5])
print(f'The solution is: {Minv@b}')
print(f'The solution is: {np.dot(Minv,b)}')