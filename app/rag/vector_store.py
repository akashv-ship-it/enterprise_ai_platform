import uuid

from sentence_transformers import SentenceTransformer
from qdrant_client.models import (
    VectorParams,
    Distance,
    PointStruct
)

from app.rag.connection import client


class VectorStore:

    def __init__(self):

        self.collection_name = "enterprise_documents"

        self.model = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

        self.vector_size = 384

        collections = [
            collection.name
            for collection in client.get_collections().collections
        ]

        if self.collection_name not in collections:

            client.create_collection(
                collection_name=self.collection_name,
                vectors_config=VectorParams(
                    size=self.vector_size,
                    distance=Distance.COSINE
                )
            )

    def add_documents(self, chunks, source=None):

        if not isinstance(chunks, list):
            raise TypeError("chunks must be a list")

        valid_chunks = [
            chunk.strip()
            for chunk in chunks
            if isinstance(chunk, str) and chunk.strip()
        ]

        if not valid_chunks:
            return 0

        embeddings = self.model.encode(valid_chunks)

        if len(embeddings) != len(valid_chunks):
            raise ValueError("Embedding count mismatch")

        points = []

        for index, (chunk, embedding) in enumerate(
            zip(valid_chunks, embeddings)
        ):

            if len(embedding) != self.vector_size:
                raise ValueError("Invalid embedding dimensions")

            points.append(
                PointStruct(
                    id=str(uuid.uuid4()),
                    vector=embedding.tolist(),
                    payload={
                        "text": chunk,
                        "source": source or "unknown",
                        "chunk_index": index
                    }
                )
            )

        client.upsert(
            collection_name=self.collection_name,
            points=points
        )

        return len(points)