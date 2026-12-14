from sentence_transformers import CrossEncoder


class DocumentReranker:

    def __init__(self):

        self.model = CrossEncoder(
            "cross-encoder/ms-marco-MiniLM-L-6-v2"
        )

    def rerank(self, query, documents, top_k=5):

        if not documents:
            return []

        pairs = [
            (query, document["text"])
            for document in documents
        ]

        scores = self.model.predict(pairs)

        ranked_results = []

        for document, score in zip(documents, scores):

            ranked_results.append({
                **document,
                "score": float(score)
            })

        ranked_results.sort(
            key=lambda item: item["score"],
            reverse=True
        )

        return ranked_results[:top_k]