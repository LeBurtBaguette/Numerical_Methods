"""
This module contains functions for performing Gaussian elimination and related operations. It is part of the course material for 6BER03 Numerical Methods for Engineers and follows the lectures on the topic.
"""

import numpy as np

def gauss_elim(A, b, *, pivot=True, vectorized=False):
    """
    Perform elimination to obtain an upper triangular matrix and return the modified A and b.

    Parameters
    ----------
    A : array-like
        Coefficient matrix.
    b : array-like
        Right-hand side vector.
    pivot : bool
        Use partial pivoting.
    vectorized : bool
        Use vectorized row operations.
    """
    if vectorized:
        return _gauss_elim_vectorized(A, b, pivot=pivot)
    if pivot:
        return _gauss_elim_pivot(A, b)
    return _gauss_elim_basic(A, b)


def _gauss_elim_basic(A, b):
    """
    Perform elimination to obtain an upper triangular matrix
    
    Parameters
    ----------
    A : array-like
        Coefficient matrix.
    b : array-like
        Right-hand side vector.
    
    Returns:
    Aprime, bprime: row echelon form of matrix A and rhs vector b
    """
    # Convert A and b to numpy arrays for easier manipulation
    A = np.array(A)
    b = np.array(b)
    
    # Perform elimination to obtain an upper triangular matrix
    N = len(b)
    for column in range(N-1):
        # Select pivot
        for row in range(column+1, N):
            # Loop over subsequent rows (below pivot)
            d = A[row, column]/A[column, column]
            A[row, :] = A[row, :] - d*A[column, :]
            b[row] = b[row] - d*b[column]

    return A,b


def _gauss_elim_pivot(A, b):
    """
    Perform elimination to obtain an upper triangular matrix
    
    Parameters
    ----------
    A : array-like
        Coefficient matrix.
    b : array-like
        Right-hand side vector.
    
    Returns:
    Aprime, bprime: row echelon form of matrix A and rhs vector b
    """
    A = np.array(A,dtype=np.float64)
    b = np.array(b,dtype=np.float64)

    assert A.shape[0] == A.shape[1], "Coefficient matrix should be square"

    N = len(b)
    for col in range(N-1):
        index = np.argmax(np.abs(A[col:, col])) + col
        temp = A[col,:].copy()
        A[col,:] = A[index,:]
        A[index,:] = temp

        temp = b[col].copy()
        b[col] = b[index]
        b[index] = temp
        for row in range(col+1,N):
            d = A[row,col] / A[col,col]
            A[row,:] = A[row,:] - d * A[col,:]
            b[row] = b[row] - d * b[col]

    return A,b


def _gauss_elim_vectorized(A, b, *, pivot=True):
    """
    Perform elimination to obtain an upper triangular matrix
    
    Input:
    A: Coefficient matrix
    b: right hand side
    pivot: whether to use partial pivoting (default True)
    
    Returns:
    Aprime, bprime: row echelon form of matrix A and rhs vector b
    """
    A = np.array(A,dtype=np.float64)
    b = np.array(b,dtype=np.float64)

    assert A.shape[0] == A.shape[1], "Coefficient matrix should be square"

    N = len(b)
    for col in range(N-1):
        if pivot:
            index = np.argmax(np.abs(A[col:, col])) + col
            A[col,:], A[index,:] = A[index,:].copy(), A[col,:].copy()
            b[col], b[index] = b[index].copy(), b[col].copy()
        for row in range(col+1,N):
            d = A[row,col] / A[col,col]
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


def forwardsub(A,b,vectorised=False):
    
    # Check the matrix - should be square
    N,M = A.shape
    if(N!=M):
        print('Matrix A in forwardSub should be square')
        return

    # Assign b to x
    x = b.copy()
    
    # Perform forward substitution
    for row in range(N):
        if vectorised:
            x[row] = x[row] - A[row, :row] @ x[:row]
        else:
            for j in range(row):
                x[row] = x[row] - A[row,j] * x[j]
        x[row] = x[row] / A[row,row]
        
    return x

if __name__ == "__main__":
    # Example usage
    A = np.array([[3, 2, -4], [2, 3, 3], [5, -3, 1]], dtype=np.float64)
    b = np.array([3, 15, 14], dtype=np.float64)

    A_upper, b_upper = gauss_elim(A, b, pivot=True)
    x = backwardsub(A_upper, b_upper)

    print("Upper triangular matrix A':")
    print(A_upper)
    print("Modified right-hand side b':")
    print(b_upper)
    print("Solution x:")
    print(x)