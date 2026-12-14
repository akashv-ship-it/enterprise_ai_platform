from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline


class TicketPriority:

    def __init__(self):
        self.model = Pipeline([
            ("tfidf", TfidfVectorizer(
                max_features=3000,
                stop_words="english"
            )),
            ("classifier", LogisticRegression(
                max_iter=1000,
                class_weight="balanced"
            ))
        ])

    def train(self, texts, labels):

        if not texts or not labels or len(texts) != len(labels):
            raise ValueError("Texts and labels must be non-empty and have equal length")

        self.model.fit(texts, labels)
        return self.model

    def predict(self, text):

        if not isinstance(text, str) or not text.strip():
            raise ValueError("Text must be a non-empty string")

        prediction = self.model.predict([text])[0]

        return {
            "priority": prediction
        }