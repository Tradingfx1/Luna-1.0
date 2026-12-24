
"""
LUNA 1.0 - CUSTOM TOKENIZER
Converts text into numbers and numbers back into text.
"""

class LunaTokenizer:

    def __init__(self):
        self.vocabulary = []
        self.token_to_id = {}
        self.id_to_token = {}

    def train(self, text):
        """Build vocabulary from training text."""
        if not isinstance(text, str) or not text:
            raise ValueError("Training text cannot be empty.")

        self.vocabulary = sorted(set(text))

        self.token_to_id = {
            token: index
            for index, token in enumerate(self.vocabulary)
        }

        self.id_to_token = {
            index: token
            for token, index in self.token_to_id.items()
        }

    def encode(self, text):
        """Convert text into numerical token IDs."""
        if not self.token_to_id:
            raise RuntimeError("Tokenizer has not been trained.")

        unknown = [
            character for character in text
            if character not in self.token_to_id
        ]

        if unknown:
            raise ValueError(
                "Text contains characters outside the vocabulary."
            )

        return [
            self.token_to_id[character]
            for character in text
        ]

    def decode(self, token_ids):
        """Convert numerical IDs back into text."""
        try:
            return "".join(
                self.id_to_token[token_id]
                for token_id in token_ids
            )
        except KeyError as error:
            raise ValueError("Unknown token ID.") from error

    def vocabulary_size(self):
        return len(self.vocabulary)


if __name__ == "__main__":
    tokenizer = LunaTokenizer()

    tokenizer.train("Hello, I am Luna!")

    encoded = tokenizer.encode("Hello, I am Luna!")
    decoded = tokenizer.decode(encoded)

    print("LUNA TOKENIZER")
    print("Vocabulary size:", tokenizer.vocabulary_size())
    print("Encoded:", encoded)
    print("Decoded:", decoded)
