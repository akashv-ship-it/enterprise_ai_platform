from app.rag.service import RAGService


class AgentTools:

    def __init__(self):
        self.rag = RAGService()

    def calculate(self, expression):
        try:
            allowed = set("0123456789+-*/(). ")

            if not all(char in allowed for char in expression):
                return {"error": "Invalid mathematical expression"}

            result = eval(expression, {"__builtins__": {}}, {})

            return {"result": result}

        except Exception:
            return {"error": "Calculation failed"}

    def search_kb(self, query):
        return self.rag.answer_context(query)

    def get_tool_schemas(self):
        return [
            {
                "name": "calculate",
                "description": "Perform mathematical calculations",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "expression": {"type": "string"}
                    },
                    "required": ["expression"]
                }
            },
            {
                "name": "search_kb",
                "description": "Search company knowledge base",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "query": {"type": "string"}
                    },
                    "required": ["query"]
                }
            }
        ]