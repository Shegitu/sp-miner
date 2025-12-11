import pickle
import networkx as nx

p = "../results/motifs_improved.pkl"
with open(p, "rb") as f:
    motifs = pickle.load(f)

# Print summary
for i, m in enumerate(motifs):
    print(f"Motif {i+1}: Nodes = {m.nodes()}, Edges = {m.edges()}")
