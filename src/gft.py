# src/gft.py

import numpy as np

def graph_fourier_transform(L, x):
    """
    Perform Graph Fourier Transform
    L: Laplacian matrix
    x: graph signal
    """
    eigvals, U = np.linalg.eigh(L)
    x_hat = U.T @ x
    return x_hat, eigvals, U

def inverse_graph_fourier_transform(U, x_hat):
    """
    Inverse Graph Fourier Transform
    """
    return U @ x_hat
