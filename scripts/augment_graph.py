import pickle
import random

# Load original dataset
p = "../data/facebook_spminer.pkl"
with open(p, "rb") as f:
    graph = pickle.load(f)

# Simple augmentation: add random edges
def augment_graph(graph, n_edges=5):
    nodes = graph["nodes"]
    edges = set(tuple(sorted(e)) for e in graph["edges"])
    new_edges = 0
    while new_edges < n_edges:
        u, v = random.sample(nodes, 2)
        if (u, v) not in edges and (v, u) not in edges:
            edges.add((u, v))
            new_edges += 1
    graph["edges"] = list(edges)
    return graph

graph_aug = augment_graph(graph)

# Save augmented graph
with open("../data/facebook_augmented.pkl", "wb") as f:
    pickle.dump(graph_aug, f)
print("Graph augmented and saved.")
