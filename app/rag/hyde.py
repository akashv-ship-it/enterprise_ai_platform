import os

from google import genai
from dotenv import load_dotenv

load_dotenv()


class HyDEGenerator:

    def __init__(self):

        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("GEMINI_API_KEY is missing")

        self.client = genai.Client(api_key=api_key)

        self.model_name = os.getenv(
            "MODEL_NAME",
            "gemini-3.8-flash"
        )

    def generate_hypothetical_document(self, query):

        if not isinstance(query, str) or not query.strip():
            raise ValueError("Query must be a non-empty string")

        prompt = f"""
Write a short hypothetical company knowledge-base passage
that directly answers the following question.

Do not include explanations outside the passage.

Question: {query}
"""

        try:
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=prompt
            )

            hypothetical_document = response.text

            if hypothetical_document and hypothetical_document.strip():
                return hypothetical_document.strip()

            return query

        except Exception as e:
            print(f"HyDE generation unavailable: {e}")
            return query