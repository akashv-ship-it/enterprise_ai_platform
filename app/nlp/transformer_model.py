import torch
from transformers import (
    AutoTokenizer,
    AutoModelForSequenceClassification
)


class TicketTransformer:

    def __init__(self, model_name="models/distilbert_ticket"):

        self.tokenizer = AutoTokenizer.from_pretrained(model_name)

        self.model = AutoModelForSequenceClassification.from_pretrained(
            model_name
        )

        self.model.eval()

    def predict(self, text):

        if not isinstance(text, str) or not text.strip():
            raise ValueError("Text must be a non-empty string")

        inputs = self.tokenizer(
            text,
            return_tensors="pt",
            truncation=True,
            padding=True,
            max_length=128
        )

        with torch.no_grad():
            outputs = self.model(**inputs)

        probabilities = torch.softmax(outputs.logits, dim=1)
        prediction = torch.argmax(probabilities, dim=1).item()

        return {
            "prediction": prediction,
            "confidence": float(probabilities.max())
        }