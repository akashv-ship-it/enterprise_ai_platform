from sentence_transformers import SentenceTransformer

from app.rag.connection import client


class DocumentRetriever:

    def __init__(self):

        self.collection_name = "enterprise_documents"

        self.model = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

    def search(self, query, limit=5):

        embedding = self.model.encode(query).tolist()

        results = client.query_points(
            collection_name=self.collection_name,
            query=embedding,
            limit=limit,
            with_payload=True
        ).points

        documents = []

        for result in results:

            payload = result.payload or {}

            documents.append({
                "text": payload.get("text", ""),
                "source": payload.get("source", "unknown"),
                "chunk_index": payload.get("chunk_index", 0),
                "score": result.score
            })

        return documents