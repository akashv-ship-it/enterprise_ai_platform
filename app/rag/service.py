from app.rag.hybrid_search import HybridSearch
from app.rag.reranker import DocumentReranker
from app.rag.query_rewriter import QueryRewriter
from app.rag.hyde import HyDEGenerator


class RAGService:

    def __init__(self):

        self.hybrid_search = HybridSearch()
        self.reranker = DocumentReranker()
        self.query_rewriter = QueryRewriter()
        self.hyde_generator = HyDEGenerator()

    def answer_context(self, query):

        # Step 1: Query Rewriting
        rewritten_query = self.query_rewriter.rewrite(query)

        # Step 2: HyDE Generation
        hypothetical_document = (
            self.hyde_generator.generate_hypothetical_document(
                rewritten_query
            )
        )

        # Step 3: Hybrid Search
        documents = self.hybrid_search.search(
            rewritten_query,
            limit=10,
            vector_query=hypothetical_document
        )

        if not documents:
            return {
                "context": "No relevant documents found.",
                "sources": [],
                "status": "NO_RESULTS"
            }

        # Step 4: Cross Encoder Reranking
        ranked_documents = self.reranker.rerank(
            query,
            documents,
            top_k=5
        )

        if not ranked_documents:
            return {
                "context": "No relevant documents found.",
                "sources": [],
                "status": "NO_RESULTS"
            }

        # Step 5: Build Context with Source Names
        context = "\n\n".join(
            f"Source: {document.get('source', 'unknown')}\n"
            f"Content: {document['text']}"
            for document in ranked_documents
        )

        sources = [
            {
                "source": document.get("source", "unknown"),
                "score": document["score"]
            }
            for document in ranked_documents
        ]

        return {
            "context": context,
            "sources": sources,
            "status": "SUCCESS"
        }