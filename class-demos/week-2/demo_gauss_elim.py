# demo_gauss_elim.py
import numpy as np

def gauss_elimination(A: np.ndarray,b: np.ndarray):
    
    assert A.shape[0] == A.shape[1], "Coefficient matrix should be square"
    
    N = len(b)
    for col in range(N-1):
        for row in range(col+1, N):
            d = A[row,col]/A[col,col]
            # for element in range(col,N):
            #     A[row,element] = A[row,element] - d * A[col,element]
            A[row,:] = A[row,:] - d * A[col,:]
            b[row] = b[row] - d * b[col]
            
    return A,b


def backwardsub(A,b,vectorised=False):
    # Performs backward substitution of Ax=b, using upper
    # triangular matrix A and right hand side b.

    # Error checking; matrix should be square
    N,M = A.shape
    if N != M:
        raise Exception('Matrix A in backwardSub should be square')

    # Assign starting solution to b
    x = b.copy()

    # Perform backsubstitution
    for row in range(N-1,-1,-1):
        if vectorised:
            x[row] = x[row] - A[row, row+1:N] @ x[row+1:N]
        else:
            for j in range(row+1,N):
                x[row] = x[row] - A[row,j]*x[j]
        x[row] = x[row] / A[row,row]

    return x


if __name__ == "__main__":
    A = np.array([1,1,1,2,1,3,3,1,6]).reshape(3,3)
    b = np.array([4,7,5])

    Aprime,bprime = gauss_elimination(A,b)

    print(Aprime, bprime)