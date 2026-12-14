import os
from dotenv import load_dotenv
from qdrant_client import QdrantClient

load_dotenv()

QDRANT_URL = os.getenv("QDRANT_URL")

if not QDRANT_URL:
    raise ValueError(
        "QDRANT_URL is missing. Please configure it in the .env file."
    )

client = QdrantClient(url=QDRANT_URL)


def check_qdrant():
    return client.get_collections()