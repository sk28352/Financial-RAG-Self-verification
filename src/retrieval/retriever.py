"""
The frozen retriever: dense search with nomic-embed-text, scoped to the question's
company and filing, top k = 10 (chosen by recall@k on tuning questions in Step 5a).
"""

import chromadb
import ollama

K = 10
QUERY_PREFIX = "search_query: "


class Retriever:
    def __init__(self, db_path="chroma_db", collection="filings", k=K):
        self.collection = chromadb.PersistentClient(path=db_path).get_collection(collection)
        self.k = k

    def retrieve(self, query, ticker, report_date, k=None):
        vector = ollama.embed(model="nomic-embed-text", input=[QUERY_PREFIX + query])["embeddings"][0]
        where = {"$and": [{"ticker": ticker}, {"report_date": report_date}]}
        res = self.collection.query(query_embeddings=[vector], n_results=k or self.k, where=where)
        return [
            {"id": i, "text": d, "chunk_type": m["chunk_type"], "distance": round(dist, 4)}
            for i, d, m, dist in zip(res["ids"][0], res["documents"][0], res["metadatas"][0], res["distances"][0])
        ]