import networkx as nx
import pickle

# Path to your edge list file
EDGE_LIST_FILE = "data/facebook_combined.txt"

# Path to save pickle
PKL_FILE = "data/facebook_spminer.pkl"

# Load edges
edges = []
with open(EDGE_LIST_FILE, "r") as f:
    for line in f:
        u, v = map(int, line.strip().split())
        edges.append((u, v))

# Build the graph as a dictionary
graph = {
    "nodes": list(set([n for edge in edges for n in edge])),
    "edges": edges
}

# Save graph to pickle
with open(PKL_FILE, "wb") as f:
    pickle.dump(graph, f)

print(f"[INFO] Graph saved to {PKL_FILE}")
print(f"[INFO] Nodes: {len(graph['nodes'])}, Edges: {len(graph['edges'])}")
