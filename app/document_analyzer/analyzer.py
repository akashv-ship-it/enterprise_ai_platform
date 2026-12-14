import os
import json
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()


class DocumentAnalyzer:

    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("GEMINI_API_KEY is missing in .env")

        self.client = genai.Client(api_key=api_key)
        self.model_name = os.getenv(
            "MODEL_NAME",
            "gemini-3.8-flash"
        )

    def analyze(self, document_text):

        prompt = f"""
        Analyze the following document.

        Return JSON with these fields:
        document_summary,
        strengths,
        gaps,
        suitability_score,
        reasoning.

        Document:
        {document_text}
        """

        response = self.client.models.generate_content(
            model=self.model_name,
            contents=prompt,
            config=types.GenerateContentConfig(
                temperature=0.2,
                top_p=0.8,
                response_mime_type="application/json"
            )
        )

        return json.loads(response.text)