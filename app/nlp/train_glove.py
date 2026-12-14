from app.nlp.glove_model import TicketGloVe


if __name__ == "__main__":

    model = TicketGloVe()

    model.load_model()

    model.save_model()

    vector = model.get_vector("payment")

    if vector is not None:
        print("Payment Vector Shape:", vector.shape)

    print("GloVe Implementation Completed!")