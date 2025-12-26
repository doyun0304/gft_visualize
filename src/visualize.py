# src/visualize.py

import matplotlib.pyplot as plt
import networkx as nx
import numpy as np

def plot_graph_signal(G, x, title="Graph Signal"):
    pos = nx.spring_layout(G, seed=42)

    fig, ax = plt.subplots()
    nx.draw(
        G, pos,
        node_color=x,
        with_labels=True,
        cmap="coolwarm",
        node_size=800,
        ax=ax
    )

    sm = plt.cm.ScalarMappable(
        cmap="coolwarm",
        norm=plt.Normalize(vmin=min(x), vmax=max(x))
    )
    sm.set_array([])

    fig.colorbar(sm, ax=ax)
    ax.set_title(title)
    plt.show()

def plot_gft_spectrum(eigvals, x_hat):
    plt.figure()
    plt.stem(eigvals, np.abs(x_hat))
    plt.xlabel("Graph Frequency (Eigenvalue)")
    plt.ylabel("Magnitude |x̂|")
    plt.title("Graph Fourier Spectrum")
    plt.show()

def plot_eigenvectors(G, eigvals, U):
    pos = nx.spring_layout(G, seed=42)

    for i in range(len(eigvals)):
        fig, ax = plt.subplots()

        nx.draw(
            G, pos,
            node_color=U[:, i],
            with_labels=True,
            cmap="coolwarm",
            node_size=800,
            ax=ax
        )

        sm = plt.cm.ScalarMappable(
            cmap="coolwarm",
            norm=plt.Normalize(
                vmin=U[:, i].min(),
                vmax=U[:, i].max()
            )
        )
        sm.set_array([])

        fig.colorbar(sm, ax=ax)
        ax.set_title(f"Eigenvector {i} (λ={eigvals[i]:.2f})")
        plt.show()
