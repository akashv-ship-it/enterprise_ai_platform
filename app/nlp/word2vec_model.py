from gensim.models import Word2Vec
from pathlib import Path
import re


class TicketWord2Vec:

    def __init__(self):
        self.model = None

    def train(self, texts):

        sentences = [
            re.findall(r"\b\w+\b", text.lower())
            for text in texts
        ]

        self.model = Word2Vec(
            sentences=sentences,
            vector_size=100,
            window=5,
            min_count=1,
            workers=4,
            epochs=100
        )

        output_path = Path("models/word2vec.model")
        output_path.parent.mkdir(parents=True, exist_ok=True)

        self.model.save(str(output_path))

        print("Word2Vec Model Trained Successfully!")
        print("Model Saved Successfully!")

    def get_vector(self, word):

        if self.model is None:
            raise ValueError("Train or load the model first")

        if word.lower() in self.model.wv:
            return self.model.wv[word.lower()]

        return None

    def load(self, path="models/word2vec.model"):

        self.model = Word2Vec.load(path)
        print("Word2Vec Model Loaded Successfully!")