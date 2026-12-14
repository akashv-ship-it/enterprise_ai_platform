from app.rag.service import RAGService
from app.rag.generator import RAGGenerator
from app.rag.memory import ConversationMemory


class EnterpriseAgent:

    def __init__(self):
        self.rag = RAGService()
        self.generator = RAGGenerator()
        self.memory = ConversationMemory()

    def run(self, query, session_id):

        history = self.memory.get_history(session_id)

        search_result = self.rag.answer_context(query)

        if search_result["status"] == "NO_RESULTS":
            answer = "Sorry, no relevant information found."
        else:
            answer = self.generator.generate(
                query,
                search_result["context"]
            )

        self.memory.save_message(session_id, "user", query)
        self.memory.save_message(session_id, "assistant", answer)

        return {
            "answer": answer,
            "sources": search_result["sources"],
            "history_count": len(history)
        }