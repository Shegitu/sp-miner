import networkx as nx
import pickle
import os

def load_facebook_graph(path):
    G = nx.read_edgelist(path, nodetype=int)
    print(f"Graph loaded: {G.number_of_nodes()} nodes, {G.number_of_edges()} edges")
    return G

def convert_to_spminer_format(G, output_path):
    spminer_dict = {
        "nodes": list(G.nodes()),
        "edges": list(G.edges()),
        "labels": {n: 1 for n in G.nodes()},  # simple label
        "directed": False
    }
    with open(output_path, "wb") as f:
        pickle.dump(spminer_dict, f)
    print(f"Saved SPMiner pkl file: {output_path}")

if __name__ == "__main__":
    input_path = "../data/facebook_combined.txt"
    output_path = "../data/facebook_spminer.pkl"

    G = load_facebook_graph(input_path)
    convert_to_spminer_format(G, output_path)
