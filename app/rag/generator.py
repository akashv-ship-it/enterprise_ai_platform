import os
from google import genai
from dotenv import load_dotenv
from tenacity import retry, wait_exponential, stop_after_attempt

load_dotenv()


class RAGGenerator:

    def __init__(self):

        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("GEMINI_API_KEY is missing")

        self.client = genai.Client(api_key=api_key)

        self.model_name = os.getenv(
            "MODEL_NAME",
            "gemini-3.8-flash"
        )

    @retry(
        wait=wait_exponential(multiplier=1, min=2, max=10),
        stop=stop_after_attempt(3)
    )
    def generate(self, query, context):

        prompt = f"""
Answer using only the provided context.

If information is unavailable, clearly say so.

Context:
{context}

Question:
{query}

Include source references where possible.
"""

        response = self.client.models.generate_content(
            model=self.model_name,
            contents=prompt
        )

        answer = response.text

        if not answer:
            raise ValueError("Gemini returned an empty response")

        return answer.strip()
    