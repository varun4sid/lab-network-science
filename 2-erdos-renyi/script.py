import random
import numpy as np
import networkx as nx
import matplotlib.pyplot as plt

n = 10
p = 0.3

G = [[0 for _ in range(n)] for _ in range(n)]

for i in range(n):
    for j in range(i + 1, n):
        if random.random() < p:
            G[i][j] = 1
            G[j][i] = 1

array = np.array(G)

G = nx.from_numpy_array(array)
pos = nx.spring_layout(G)
nx.draw(G, pos, with_labels=True, node_color='skyblue', edge_color='grey', node_size=500, font_size=16)
plt.title(f"Erdős-Rényi Graph (n={n}, p={p})")
plt.show()
