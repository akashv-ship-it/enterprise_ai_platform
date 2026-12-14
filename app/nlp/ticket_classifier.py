from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline


class TicketClassifier:

    def __init__(self):
        self.model = Pipeline([
            ("tfidf", TfidfVectorizer(
                max_features=5000,
                stop_words="english"
            )),
            ("classifier", LogisticRegression(
                max_iter=1000,
                class_weight="balanced"
            ))
        ])

    def train(self, texts, labels):
        self.model.fit(texts, labels)
        return self.model

    def predict(self, text):
        prediction = self.model.predict([text])[0]
        probabilities = self.model.predict_proba([text])[0]

        return {
            "category": prediction,
            "confidence": float(max(probabilities))
        }