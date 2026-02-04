import faiss
import numpy as np

def build_index(vectors):
    dim = len(vectors[0])
    index = faiss.IndexFlatL2(dim)
    index.add(np.array(vectors).astype("float32"))
    return index

def search(index, query_vector, k=5):
    _, ids = index.search(query_vector.reshape(1, -1), k)
    return ids[0]
