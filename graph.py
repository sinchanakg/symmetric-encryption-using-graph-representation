import time
import numpy as np
import matplotlib.pyplot as plt
import networkx as nx
import string


class GraphDrawer:
    def __init__(self):
        chars = string.ascii_lowercase + " "
        self.reverse_lookup = {i + 1: char for i, char in enumerate(chars)}

    def draw_graph(self, adj_matrix, nodes):
        start_time = time.perf_counter()

        G = nx.Graph()
        labels = {}

        for i, node in enumerate(nodes):
            char_label = self.reverse_lookup.get(node, str(node))
            
            G.add_node(i, label=char_label)
            labels[i] = char_label

        zero_edges = []
        normal_edges = []
        for i in range(len(nodes)):
            for j in range(i + 1, len(nodes)):
                weight = adj_matrix[i, j]
                if j == i + 1 or weight != 0 or (i == 1 and j == len(nodes) - 1):
                    G.add_edge(i, j, weight=weight)
                    (zero_edges if weight == 0 else normal_edges).append((i, j))

        pos = {}
        n = len(nodes)
        angle_step = 2 * np.pi / n
        for k in range(n):
            angle = -k * angle_step
            pos[k] = (np.cos(angle), np.sin(angle))

        edge_labels = nx.get_edge_attributes(G, 'weight')

        plt.figure(figsize=(8, 8))
        nx.draw_networkx_nodes(G, pos, node_size=1200, node_color="skyblue", edgecolors="black")
        nx.draw_networkx_labels(G, pos, labels, font_size=14, font_weight="bold")
        nx.draw_networkx_edges(G, pos, edgelist=normal_edges, width=2, edge_color="black")
        nx.draw_networkx_edges(G, pos, edgelist=zero_edges, width=1, edge_color="gray", style="dotted")
        nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=10)

        plt.axis("off")
        plt.title("Graph Representation", fontsize=16)
        plt.show()

        end_time = time.perf_counter()
        return end_time - start_time
