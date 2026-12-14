import joblib
from pathlib import Path

from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression


# Training data
texts = [
    "My payment failed and I cannot complete the transaction",
    "I was charged twice for the same order",
    "Please refund my money immediately",
    "My account is locked and I cannot login",
    "I forgot my password",
    "I cannot access my account",
    "My delivery is delayed",
    "Where is my order",
    "My package has not arrived",
    "The application keeps crashing",
    "The website is not working",
    "I am unable to use the application",
    "Thank you for resolving my issue",
    "Excellent customer service",
    "I am happy with your service",
    "I need information about my bill",
    "Can you explain the subscription plan",
    "I want to know the delivery charges"
]


priority_labels = [
    "High", "High", "High",
    "High", "Medium", "High",
    "Medium", "Low", "Medium",
    "High", "High", "High",
    "Low", "Low", "Low",
    "Low", "Low", "Low"
]

sentiment_labels = [
    "Negative", "Negative", "Negative",
    "Negative", "Neutral", "Negative",
    "Negative", "Neutral", "Negative",
    "Negative", "Negative", "Negative",
    "Positive", "Positive", "Positive",
    "Neutral", "Neutral", "Neutral"
]

intent_labels = [
    "Payment", "Billing", "Refund",
    "Account Access", "Account Access", "Account Access",
    "Delivery", "Order Tracking", "Delivery",
    "Technical Support", "Technical Support", "Technical Support",
    "General Feedback", "General Feedback", "General Feedback",
    "Billing Inquiry", "Subscription Inquiry", "Delivery Inquiry"
]


def train_model(labels, model_name):

    model = Pipeline([
        ("tfidf", TfidfVectorizer()),
        ("classifier", LogisticRegression(max_iter=1000))
    ])

    model.fit(texts, labels)

    output_path = Path("models") / f"{model_name}_model.pkl"
    joblib.dump(model, output_path)

    print(f"{model_name} Model Saved Successfully!")


if __name__ == "__main__":

    Path("models").mkdir(exist_ok=True)

    train_model(priority_labels, "priority")
    train_model(sentiment_labels, "sentiment")
    train_model(intent_labels, "intent")

    print("\nAll Ticket Attribute Models Trained Successfully!")