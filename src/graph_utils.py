# src/graph.py

import networkx as nx
import numpy as np

def create_path_graph(n):
    """
    Create a path graph and return graph + Laplacian matrix
    """
    G = nx.path_graph(n)
    L = nx.laplacian_matrix(G).toarray()
    return G, L

def create_random_graph(n, p=0.3, seed=42):
    G = nx.erdos_renyi_graph(n, p, seed=seed)
    L = nx.laplacian_matrix(G).toarray()
    return G, L