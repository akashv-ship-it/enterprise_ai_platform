import torch
from pathlib import Path
from torch.utils.data import DataLoader
from transformers import AutoTokenizer, AutoModelForSequenceClassification

from app.nlp.dataset import TicketDataset


# Training data
texts = [
    "My payment failed",
    "I was charged twice",
    "I need a refund",
    "My account is locked",
    "I forgot my password",
    "I cannot login",
    "My delivery is delayed",
    "Where is my order",
    "My package has not arrived",
    "The application keeps crashing",
    "Website is not working",
    "I cannot use the application"
]

# 0 = Billing, 1 = Account, 2 = Delivery, 3 = Technical
labels = [
    0, 0, 0,
    1, 1, 1,
    2, 2, 2,
    3, 3, 3
]


def train():

    model_name = "distilbert-base-uncased"

    tokenizer = AutoTokenizer.from_pretrained(model_name)

    model = AutoModelForSequenceClassification.from_pretrained(
        model_name,
        num_labels=4
    )

    dataset = TicketDataset(
        texts,
        labels,
        tokenizer
    )

    dataloader = DataLoader(
        dataset,
        batch_size=4,
        shuffle=True
    )

    device = torch.device(
        "cuda" if torch.cuda.is_available() else "cpu"
    )

    model.to(device)

    optimizer = torch.optim.AdamW(
        model.parameters(),
        lr=2e-5
    )

    epochs = 2

    for epoch in range(epochs):

        model.train()
        total_loss = 0

        for batch in dataloader:

            input_ids = batch["input_ids"].to(device)
            attention_mask = batch["attention_mask"].to(device)
            labels_batch = batch["labels"].to(device)

            optimizer.zero_grad()

            outputs = model(
                input_ids=input_ids,
                attention_mask=attention_mask,
                labels=labels_batch
            )

            loss = outputs.loss
            loss.backward()

            optimizer.step()

            total_loss += loss.item()

        print(
            f"Epoch {epoch + 1}/{epochs} "
            f"Loss: {total_loss / len(dataloader):.4f}"
        )

    output_dir = Path("models/distilbert_ticket")
    output_dir.mkdir(parents=True, exist_ok=True)

    model.save_pretrained(output_dir)
    tokenizer.save_pretrained(output_dir)

    print("\nDistilBERT Fine-tuning Completed!")
    print("Model Saved Successfully!")


if __name__ == "__main__":
    train()