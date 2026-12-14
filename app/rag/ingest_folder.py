from pathlib import Path

from app.rag.chunker import DocumentChunker
from app.rag.vector_store import VectorStore


def ingest_folder():

    documents_path = Path("data/documents")

    files = sorted(documents_path.glob("*.txt"))

    if not files:
        print("No documents found!")
        return

    chunker = DocumentChunker()
    vector_store = VectorStore()

    total_chunks = 0

    for file in files:

        text = file.read_text(encoding="utf-8")

        chunks = chunker.split_text(text)

        count = vector_store.add_documents(
            chunks,
            source=file.name
        )

        total_chunks += count

        print(f"{file.name} - {count} chunks uploaded")

    print("\nIngestion Completed!")
    print(f"Documents: {len(files)}")
    print(f"Total Chunks: {total_chunks}")


if __name__ == "__main__":
    ingest_folder()