import pickle
import sys
from pathlib import Path
import networkx as nx
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent.parent
MINER_DIR = BASE_DIR / "miner"
sys.path.append(str(MINER_DIR))

from spminer_improved import ImprovedSPMiner

data_path = BASE_DIR / "data" / "facebook_spminer.pkl"
results_path = BASE_DIR / "results" / "motifs_improved.pkl"
image_dir = BASE_DIR / "results" / "motifs"
image_dir.mkdir(parents=True, exist_ok=True)

with open(data_path, "rb") as f:
    raw_graph = pickle.load(f)

G = nx.Graph()
G.add_nodes_from(raw_graph["nodes"])
G.add_edges_from(raw_graph["edges"])

if "node_features" in raw_graph:
    for n, attrs in raw_graph["node_features"].items():
        for key, val in attrs.items():
            G.nodes[n][key] = val

miner = ImprovedSPMiner(top_k=50, max_subgraph_size=4, node_feature_attr="activity")
motifs = miner.mine(G)

for i, m in enumerate(motifs, 1):
    print(f"Motif {i}: Nodes = {list(m.nodes())}, Edges = {list(m.edges())}")
    plt.figure(figsize=(4, 4))
    pos = nx.spring_layout(m)
    nx.draw(m, pos, with_labels=True, node_color="skyblue", edge_color="gray")
    plt.title(f"Motif {i}")
    plt.savefig(image_dir / f"motif_{i}.png")
    plt.show()

with open(results_path, "wb") as f:
    pickle.dump(motifs, f)

print(f"Results saved to: {results_path}")
print(f"Motif diagrams saved to: {image_dir}")
