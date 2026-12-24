
"""
LUNA 1.0 - NEURAL NETWORK TRAINING ENGINE

Trains Luna's randomly initialized neural network
using an approved text corpus.
"""

import json
import torch
import torch.nn.functional as F

from pathlib import Path

from brain.neural_network import LunaBrain
from brain.tokenizer import LunaTokenizer

from config import MAX_SEQUENCE_LENGTH


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_FILE = PROJECT_ROOT / "learning" / "training_corpus.txt"
CHECKPOINT_DIR = PROJECT_ROOT / "checkpoints"
CHECKPOINT_FILE = CHECKPOINT_DIR / "luna_brain.pt"
VOCAB_FILE = CHECKPOINT_DIR / "luna_vocabulary.json"


# Training settings
BATCH_SIZE = 8
LEARNING_RATE = 0.0003
TRAINING_STEPS = 500
SAVE_INTERVAL = 100


def load_training_data():

    if not DATA_FILE.exists():
        raise FileNotFoundError(
            "Training corpus not found: " + str(DATA_FILE)
        )

    text = DATA_FILE.read_text(encoding="utf-8")

    if len(text) < MAX_SEQUENCE_LENGTH + 2:
        raise ValueError(
            "Training corpus is too small. "
            "Add more approved text."
        )

    tokenizer = LunaTokenizer()
    tokenizer.train(text)

    encoded = torch.tensor(
        tokenizer.encode(text),
        dtype=torch.long
    )

    return encoded, tokenizer


def get_batch(data):

    starts = torch.randint(
        0,
        len(data) - MAX_SEQUENCE_LENGTH - 1,
        (BATCH_SIZE,)
    )

    inputs = torch.stack([
        data[start:start + MAX_SEQUENCE_LENGTH]
        for start in starts
    ])

    targets = torch.stack([
        data[start + 1:start + MAX_SEQUENCE_LENGTH + 1]
        for start in starts
    ])

    return inputs, targets


def save_checkpoint(model, optimizer, tokenizer, step, loss):

    CHECKPOINT_DIR.mkdir(parents=True, exist_ok=True)

    torch.save(
        {
            "model_state": model.state_dict(),
            "optimizer_state": optimizer.state_dict(),
            "step": step,
            "loss": loss,
            "vocab_size": tokenizer.vocabulary_size()
        },
        CHECKPOINT_FILE
    )

    VOCAB_FILE.write_text(
        json.dumps(
            tokenizer.vocabulary,
            ensure_ascii=False,
            indent=2
        ),
        encoding="utf-8"
    )

    print("Checkpoint saved at step:", step)


def train():

    torch.manual_seed(42)

    print("Initializing LUNA 1.0 training...")

    data, tokenizer = load_training_data()

    vocabulary_size = tokenizer.vocabulary_size()

    print("Vocabulary size:", vocabulary_size)
    print("Training characters:", len(data))

    model = LunaBrain(vocab_size=vocabulary_size)

    optimizer = torch.optim.AdamW(
        model.parameters(),
        lr=LEARNING_RATE
    )

    model.train()

    for step in range(1, TRAINING_STEPS + 1):

        inputs, targets = get_batch(data)

        optimizer.zero_grad()

        _, loss = model(inputs, targets)

        loss.backward()

        torch.nn.utils.clip_grad_norm_(
            model.parameters(), 1.0
        )

        optimizer.step()

        if step % 10 == 0:
            print(
                f"Step {step}/{TRAINING_STEPS} "
                f"| Loss: {loss.item():.4f}"
            )

        if step % SAVE_INTERVAL == 0:
            save_checkpoint(
                model,
                optimizer,
                tokenizer,
                step,
                loss.item()
            )

    save_checkpoint(
        model,
        optimizer,
        tokenizer,
        TRAINING_STEPS,
        loss.item()
    )

    print("LUNA 1.0 training experiment completed.")


if __name__ == "__main__":
    train()
