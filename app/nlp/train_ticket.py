import os
import joblib

from app.nlp.ticket_classifier import TicketClassifier


texts = [
    "My payment failed",
    "I was charged twice",
    "Refund my money",
    "I cannot login to my account",
    "Password reset is not working",
    "Account access problem",
    "Product delivery is delayed",
    "I have not received my order",
    "Package tracking issue",
    "App is crashing",
    "Website is very slow",
    "Technical error in application"
]

labels = [
    "Billing",
    "Billing",
    "Billing",
    "Account",
    "Account",
    "Account",
    "Delivery",
    "Delivery",
    "Delivery",
    "Technical",
    "Technical",
    "Technical"
]

os.makedirs("models", exist_ok=True)

classifier = TicketClassifier()
classifier.train(texts, labels)

joblib.dump(classifier.model, "models/ticket_model.pkl")

print("Ticket Classification Model Trained Successfully!")