
"""
LUNA 1.0 - MEMORY STORE
Private persistent memory system.
"""

import json
from pathlib import Path
from datetime import datetime, timezone

MEMORY_FILE = Path(__file__).parent / "luna_memory.json"


def load_memories():
    """Load saved memories."""
    if not MEMORY_FILE.exists():
        return []

    try:
        with open(MEMORY_FILE, "r", encoding="utf-8") as file:
            memories = json.load(file)

        return memories if isinstance(memories, list) else []

    except (json.JSONDecodeError, OSError):
        return []


def save_memories(memories):
    """Save memories to private storage."""
    MEMORY_FILE.parent.mkdir(parents=True, exist_ok=True)

    temporary_file = MEMORY_FILE.with_suffix(".tmp")

    with open(temporary_file, "w", encoding="utf-8") as file:
        json.dump(memories, file, indent=4, ensure_ascii=False)

    temporary_file.replace(MEMORY_FILE)


def remember(information, category="general"):
    """Store a new memory."""
    if not isinstance(information, str) or not information.strip():
        raise ValueError("Memory cannot be empty.")

    memories = load_memories()

    memory = {
        "id": len(memories) + 1,
        "information": information.strip(),
        "category": category,
        "created_at": datetime.now(timezone.utc).isoformat()
    }

    memories.append(memory)
    save_memories(memories)

    return memory


def recall(category=None):
    """Retrieve saved memories."""
    memories = load_memories()

    if category is None:
        return memories

    return [
        memory for memory in memories
        if memory.get("category") == category
    ]


def forget(memory_id):
    """Delete a memory by its ID."""
    memories = load_memories()

    updated = [
        memory for memory in memories
        if memory.get("id") != memory_id
    ]

    if len(updated) == len(memories):
        return False

    save_memories(updated)
    return True
