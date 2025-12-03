import matplotlib.pyplot as plt
import networkx as nx


def save_static_graph(G, output_path="app/data/attack_graph.png"):
    plt.figure(figsize=(18, 10))
    pos = nx.spring_layout(G, seed=42)

    nx.draw_networkx_nodes(G, pos, node_size=700, node_color="#5DADE2")
    nx.draw_networkx_edges(G, pos, arrowstyle="->", arrowsize=20)
    nx.draw_networkx_labels(G, pos, font_size=8)

    plt.axis("off")
    plt.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close()
