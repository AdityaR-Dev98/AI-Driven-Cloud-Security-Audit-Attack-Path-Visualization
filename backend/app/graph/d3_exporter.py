import json


def export_for_d3(G, output_path="app/data/attack_graph_d3.json"):
    nodes = []
    links = []

    # nodes
    for node, attrs in G.nodes(data=True):
        nodes.append({
            "id": node,
            "group": attrs.get("type", "resource"),
            "meta": attrs
        })

    # edges
    for src, dst, attrs in G.edges(data=True):
        links.append({
            "source": src,
            "target": dst,
            "relation": attrs.get("relation")
        })

    data = {"nodes": nodes, "links": links}

    with open(output_path, "w") as f:
        json.dump(data, f, indent=4)

    return data
