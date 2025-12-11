import networkx as nx
import itertools
from tqdm import tqdm
import multiprocessing

class ImprovedSPMiner:
    def __init__(self, top_k=50, max_subgraph_size=4):
        self.top_k = top_k
        self.max_subgraph_size = max_subgraph_size

    # ----------------------------------------
    # Candidate filtering (degree-based)
    # ----------------------------------------
    def filter_candidates(self, G):
        print("Filtering candidate nodes...")
        degrees = dict(G.degree())
        degree_limit = max(degrees.values()) * 0.1
        candidates = [n for n, d in degrees.items() if d >= degree_limit]
        print(f"Candidates remaining: {len(candidates)}")
        return candidates

    # ----------------------------------------
    # Mining motifs with hashing
    # ----------------------------------------
    def mine(self, G):
        candidates = self.filter_candidates(G)
        motifs = set()  # using set of hashes to avoid duplicates

        print("Enumerating subgraphs...")

        for size in range(3, self.max_subgraph_size + 1):
            print(f"Searching subgraphs of size {size}...")

            for nodes in tqdm(itertools.combinations(candidates, size)):
                subgraph = G.subgraph(nodes).copy()

                # Skip disconnected or empty subgraphs
                if subgraph.number_of_edges() == 0:
                    continue

                # Compute canonical hash
                canon_hash = nx.weisfeiler_lehman_graph_hash(subgraph)

                motifs.add(canon_hash)

                # Stop early if we reach top_k
                if len(motifs) >= self.top_k:
                    break

        # Convert set → list for saving
        return list(motifs)
