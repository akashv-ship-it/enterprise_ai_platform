import uuid
from sentence_transformers import SentenceTransformer
from qdrant_client.models import PointStruct
from app.rag.connection import client


COLLECTION_NAME = "enterprise_documents"

model = SentenceTransformer("all-MiniLM-L6-v2")


documents = [
    "Customer satisfaction is important for business growth.",
    "Our company provides customer support through email and phone.",
    "Customers can request refunds within 30 days of purchase.",
    "The sales department handles customer orders and revenue tracking.",
    "Customer retention improves through better service and support."
]


def ingest_documents():
    embeddings = model.encode(documents)

    points = []

    for index, document in enumerate(documents):
        points.append(
            PointStruct(
                id=str(uuid.uuid4()),
                vector=embeddings[index].tolist(),
                payload={
                    "text": document,
                    "source": f"sample_document_{index + 1}"
                }
            )
        )

    client.upsert(
        collection_name=COLLECTION_NAME,
        points=points
    )

    print(f"Successfully uploaded {len(points)} documents!")


if __name__ == "__main__":
    ingest_documents()