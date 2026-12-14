import os

from google import genai
from dotenv import load_dotenv

load_dotenv()


class QueryRewriter:

    def __init__(self):

        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("GEMINI_API_KEY is missing")

        self.client = genai.Client(api_key=api_key)

        self.model_name = os.getenv(
            "MODEL_NAME",
            "gemini-3.8-flash"
        )

    def rewrite(self, query):

        if not isinstance(query, str) or not query.strip():
            raise ValueError("Query must be a non-empty string")

        prompt = f"""
Rewrite the following user question into a clear,
search-friendly query for a company knowledge base.

Keep the original meaning.
Return only the rewritten query.

Question: {query}
"""

        try:
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=prompt
            )

            rewritten_query = response.text

            if rewritten_query and rewritten_query.strip():
                return rewritten_query.strip()

            return query

        except Exception as e:
            print(f"Query rewriting unavailable: {e}")
            return query