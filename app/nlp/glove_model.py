import gensim.downloader as api
from pathlib import Path


class TicketGloVe:

    def __init__(self):
        self.model = None

    def load_model(self):

        print("Loading GloVe embeddings...")

        self.model = api.load("glove-wiki-gigaword-100")

        print("GloVe Model Loaded Successfully!")

    def get_vector(self, word):

        if self.model is None:
            raise ValueError("Load the GloVe model first")

        if not isinstance(word, str) or not word.strip():
            raise ValueError("Word must be a non-empty string")

        word = word.lower().strip()

        if word in self.model:
            return self.model[word]

        return None

    def save_model(self):

        if self.model is None:
            raise ValueError("Load the GloVe model first")

        output_path = Path("models/glove_vectors.kv")
        output_path.parent.mkdir(parents=True, exist_ok=True)

        self.model.save(str(output_path))

        print("GloVe Model Saved Successfully!")