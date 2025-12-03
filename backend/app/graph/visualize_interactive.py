import json
import networkx as nx

def export_interactive_graph(G, output_path="app/data/attack_graph_interactive.html"):
    data = nx.readwrite.json_graph.node_link_data(G)

    html_template = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Attack Graph</title>
        <script type="text/javascript" src="https://unpkg.com/vis-network/standalone/umd/vis-network.min.js"></script>
        <style>
            #mynetwork {{
                width: 100%;
                height: 900px;
                border: 1px solid #ccc;
            }}
        </style>
    </head>
    <body>
    <h3 style="font-family: Arial;">AWS Attack Graph</h3>
    <div id="mynetwork"></div>

    <script>
        var data = {json.dumps(data)};

        var nodes = new vis.DataSet(
            data.nodes.map(n => {{
                return {{ id: n.id, label: n.id, group: n.type }};
            }})
        );

        var edges = new vis.DataSet(
            data.links.map(l => {{
                return {{ from: l.source, to: l.target, arrows: 'to', label: l.relation }};
            }})
        );

        var container = document.getElementById('mynetwork');
        var networkData = {{ nodes: nodes, edges: edges }};

        var options = {{
            nodes: {{
                shape: 'dot',
                size: 15,
                font: {{
                    size: 14
                }}
            }},
            edges: {{
                arrows: {{
                    to: {{ enabled: true }}
                }},
                smooth: false
            }},
            physics: {{
                enabled: true
            }}
        }};

        var network = new vis.Network(container, networkData, options);
    </script>
    </body>
    </html>
    """

    with open(output_path, "w") as f:
        f.write(html_template)

    return output_path
