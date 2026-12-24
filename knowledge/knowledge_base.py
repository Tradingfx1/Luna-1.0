
"""
LUNA 1.0 - KNOWLEDGE BASE
Stores and retrieves information from approved sources.
"""

import json
from pathlib import Path
from datetime import datetime, timezone

KNOWLEDGE_FILE = Path(__file__).parent / "knowledge.json"


def load_knowledge():
    if not KNOWLEDGE_FILE.exists():
        return []

    try:
        with open(KNOWLEDGE_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        return data if isinstance(data, list) else []

    except (json.JSONDecodeError, OSError):
        return []


def save_knowledge(entries):
    temporary_file = KNOWLEDGE_FILE.with_suffix(".tmp")

    with open(temporary_file, "w", encoding="utf-8") as file:
        json.dump(entries, file, indent=4, ensure_ascii=False)

    temporary_file.replace(KNOWLEDGE_FILE)


def add_knowledge(title, content, source="owner"):
    """Add information to Luna's knowledge base."""

    if not title.strip() or not content.strip():
        raise ValueError("Title and content are required.")

    entries = load_knowledge()

    entry = {
        "id": max(
            (item.get("id", 0) for item in entries),
            default=0
        ) + 1,
        "title": title.strip(),
        "content": content.strip(),
        "source": source,
        "approved": source == "owner",
        "created_at": datetime.now(timezone.utc).isoformat()
    }

    entries.append(entry)
    save_knowledge(entries)

    return entry


def search_knowledge(query):
    """Search approved knowledge using simple text matching."""

    query_words = query.lower().split()

    if not query_words:
        return []

    results = []

    for entry in load_knowledge():
        if not entry.get("approved", False):
            continue

        searchable_text = (
            entry.get("title", "") + " " +
            entry.get("content", "")
        ).lower()

        matches = sum(
            word in searchable_text
            for word in query_words
        )

        if matches:
            results.append({
                **entry,
                "relevance": matches
            })

    return sorted(
        results,
        key=lambda item: item["relevance"],
        reverse=True
    )


def approve_knowledge(entry_id):
    """Approve an entry before Luna can use it."""

    entries = load_knowledge()

    for entry in entries:
        if entry.get("id") == entry_id:
            entry["approved"] = True
            save_knowledge(entries)
            return True

    return False


if __name__ == "__main__":
    print("LUNA 1.0 KNOWLEDGE BASE")
    print("Knowledge entries:", len(load_knowledge()))
