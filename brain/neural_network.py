
"""
LUNA 1.0 - ORIGINAL NEURAL NETWORK
A small decoder-only Transformer.
Starts with randomly initialized weights.
"""

import torch
import torch.nn as nn
import torch.nn.functional as F

from config import (
    EMBEDDING_SIZE,
    HIDDEN_SIZE,
    MAX_SEQUENCE_LENGTH
)


class CausalSelfAttention(nn.Module):

    def __init__(self, embedding_size, heads=4):
        super().__init__()

        assert embedding_size % heads == 0

        self.heads = heads
        self.head_size = embedding_size // heads

        self.query = nn.Linear(embedding_size, embedding_size)
        self.key = nn.Linear(embedding_size, embedding_size)
        self.value = nn.Linear(embedding_size, embedding_size)
        self.output = nn.Linear(embedding_size, embedding_size)

    def forward(self, x):

        batch, sequence, channels = x.shape

        q = self.query(x)
        k = self.key(x)
        v = self.value(x)

        q = q.view(batch, sequence, self.heads, self.head_size)
        k = k.view(batch, sequence, self.heads, self.head_size)
        v = v.view(batch, sequence, self.heads, self.head_size)

        q = q.transpose(1, 2)
        k = k.transpose(1, 2)
        v = v.transpose(1, 2)

        scores = q @ k.transpose(-2, -1)
        scores = scores / (self.head_size ** 0.5)

        mask = torch.tril(
            torch.ones(sequence, sequence, device=x.device)
        ).bool()

        scores = scores.masked_fill(~mask, float("-inf"))

        attention = F.softmax(scores, dim=-1)

        result = attention @ v

        result = result.transpose(1, 2).contiguous()
        result = result.view(batch, sequence, channels)

        return self.output(result)


class FeedForward(nn.Module):

    def __init__(self, embedding_size, hidden_size):
        super().__init__()

        self.network = nn.Sequential(
            nn.Linear(embedding_size, hidden_size),
            nn.GELU(),
            nn.Linear(hidden_size, embedding_size)
        )

    def forward(self, x):
        return self.network(x)


class TransformerBlock(nn.Module):

    def __init__(self, embedding_size, hidden_size):
        super().__init__()

        self.attention = CausalSelfAttention(embedding_size)
        self.feed_forward = FeedForward(
            embedding_size, hidden_size
        )

        self.norm1 = nn.LayerNorm(embedding_size)
        self.norm2 = nn.LayerNorm(embedding_size)

    def forward(self, x):

        x = x + self.attention(self.norm1(x))
        x = x + self.feed_forward(self.norm2(x))

        return x


class LunaBrain(nn.Module):

    def __init__(self, vocab_size, layers=4):
        super().__init__()

        if vocab_size < 2:
            raise ValueError("Vocabulary must contain at least 2 tokens.")

        self.vocab_size = vocab_size

        self.token_embedding = nn.Embedding(
            vocab_size, EMBEDDING_SIZE
        )

        self.position_embedding = nn.Embedding(
            MAX_SEQUENCE_LENGTH, EMBEDDING_SIZE
        )

        self.blocks = nn.Sequential(
            *[
                TransformerBlock(EMBEDDING_SIZE, HIDDEN_SIZE)
                for _ in range(layers)
            ]
        )

        self.final_norm = nn.LayerNorm(EMBEDDING_SIZE)

        self.language_head = nn.Linear(
            EMBEDDING_SIZE, vocab_size, bias=False
        )

    def forward(self, token_ids, targets=None):

        batch, sequence = token_ids.shape

        if sequence > MAX_SEQUENCE_LENGTH:
            raise ValueError("Input sequence is too long.")

        if token_ids.min() < 0 or token_ids.max() >= self.vocab_size:
            raise ValueError("Token ID is outside the vocabulary.")

        positions = torch.arange(
            sequence, device=token_ids.device
        )

        x = self.token_embedding(token_ids)
        x = x + self.position_embedding(positions)

        x = self.blocks(x)
        x = self.final_norm(x)

        logits = self.language_head(x)

        loss = None

        if targets is not None:

            if targets.min() < 0 or targets.max() >= self.vocab_size:
                raise ValueError("Target ID is outside the vocabulary.")

            loss = F.cross_entropy(
                logits.reshape(-1, self.vocab_size),
                targets.reshape(-1)
            )

        return logits, loss


def count_parameters(model):

    return sum(
        parameter.numel()
        for parameter in model.parameters()
        if parameter.requires_grad
    )


if __name__ == "__main__":

    brain = LunaBrain(vocab_size=100)

    sample = torch.randint(0, 100, (2, 16))

    logits, loss = brain(sample)

    print("LUNA 1.0 NEURAL NETWORK")
    print("-----------------------")
    print("Brain initialized successfully.")
    print("Output shape:", logits.shape)
    print("Trainable parameters:", count_parameters(brain))
    print("Pretrained weights: NONE")
