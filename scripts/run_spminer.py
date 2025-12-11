import sys
import os
sys.path.append(os.path.abspath(".."))

import pickle
from miner.spminer import SPMiner
import time
import psutil

def run_mining(pkl_path, results_path):
    with open(pkl_path, "rb") as f:
        graph = pickle.load(f)

    miner = SPMiner(top_k=30, max_subgraph_size=6)

    start = time.time()
    process = psutil.Process(os.getpid())

    motifs = miner.mine(graph)

    duration = time.time() - start
    memory = process.memory_info().rss / (1024 * 1024)

    print("Runtime:", duration, "seconds")
    print("Memory:", memory, "MB")
    print("Motifs found:", len(motifs))

    with open(results_path, "wb") as f:
        pickle.dump(motifs, f)

if __name__ == "__main__":
    run_mining("../data/facebook_spminer.pkl", "../results/motifs.pkl")
