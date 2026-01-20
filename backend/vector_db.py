import faiss

class VectorDB:
    def __init__(self, dim=512):
        self.index = faiss.IndexFlatIP(dim)  # cosine similarity
        self.timestamps = []

    def add(self, vector, timestamp):
        self.index.add(vector)
        self.timestamps.append(timestamp)

    def search(self, query_vector, top_k=15):
        scores, indices = self.index.search(query_vector, top_k)
        return [self.timestamps[i] for i in indices[0] if i != -1]
