
"""
LUNA 1.0 - Main Configuration
Private Personal Artificial Intelligence
"""

PROJECT_NAME = "LUNA 1.0"
VERSION = "1.0.0"
OWNER_ONLY = True

# AI development settings
DEVICE = "auto"
LEARNING_ENABLED = True
MEMORY_ENABLED = True
KNOWLEDGE_ENABLED = True

# Neural network settings
VOCAB_SIZE = 10000
EMBEDDING_SIZE = 128
HIDDEN_SIZE = 256
MAX_SEQUENCE_LENGTH = 128

# Security settings
REQUIRE_AUTHENTICATION = True
REQUIRE_APPROVAL_FOR_EXTERNAL_ACTIONS = True

# Development mode
DEBUG = True

print(f"{PROJECT_NAME} configuration loaded.")
