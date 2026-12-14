from rank_bm25 import BM25Okapi

from app.rag.retriever import DocumentRetriever
from app.rag.connection import client


class HybridSearch:

    def __init__(self):

        self.retriever = DocumentRetriever()
        self.collection_name = "enterprise_documents"

        self.documents = []
        self.bm25 = None

        self.refresh_index()

    def get_all_documents(self):

        documents = []
        offset = None

        while True:

            records, next_offset = client.scroll(
                collection_name=self.collection_name,
                limit=100,
                offset=offset,
                with_payload=True,
                with_vectors=False
            )

            for record in records:

                payload = record.payload or {}

                documents.append({
                    "text": payload.get("text", ""),
                    "source": payload.get("source", "unknown"),
                    "chunk_index": payload.get("chunk_index", 0)
                })

            if next_offset is None:
                break

            offset = next_offset

        return [
            document for document in documents
            if document["text"].strip()
        ]

    def refresh_index(self):

        self.documents = self.get_all_documents()

        if self.documents:

            tokenized_documents = [
                document["text"].lower().split()
                for document in self.documents
            ]

            self.bm25 = BM25Okapi(tokenized_documents)

        else:
            self.bm25 = None

    def search(self, query, limit=5, vector_query=None):

        vector_results = self.retriever.search(
            vector_query or query,
            limit=limit
        )

        if not self.documents or self.bm25 is None:
            return vector_results

        scores = self.bm25.get_scores(
            query.lower().split()
        )

        bm25_ranked = sorted(
            zip(self.documents, scores),
            key=lambda item: item[1],
            reverse=True
        )[:limit]

        rankings = {}

        for rank, result in enumerate(vector_results, start=1):

            key = result["text"]

            rankings[key] = {
                **result,
                "score": 1 / (60 + rank)
            }

        for rank, (document, score) in enumerate(
            bm25_ranked,
            start=1
        ):

            key = document["text"]

            if key in rankings:

                rankings[key]["score"] += 1 / (60 + rank)

            else:

                rankings[key] = {
                    **document,
                    "score": 1 / (60 + rank)
                }

        return sorted(
            rankings.values(),
            key=lambda item: item["score"],
            reverse=True
        )[:limit]