from app.nlp.word2vec_model import TicketWord2Vec


texts = [
    "payment failed transaction error",
    "money deducted from my account",
    "refund not received",
    "account login problem",
    "password reset issue",
    "cannot access my account",
    "delivery delayed package missing",
    "order not delivered",
    "track my shipment",
    "application crashing frequently",
    "website technical error",
    "software not working"
]


if __name__ == "__main__":

    model = TicketWord2Vec()

    model.train(texts)

    vector = model.get_vector("payment")

    print("Payment Vector Shape:", vector.shape)