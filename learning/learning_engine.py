
"""
LUNA 1.0 - LEARNING ENGINE
Tracks learning progress and evaluates improvements.
"""

import json
from pathlib import Path
from datetime import datetime, timezone


PROJECT_ROOT = Path(__file__).resolve().parent.parent
PROGRESS_FILE = PROJECT_ROOT / "checkpoints" / "learning_progress.json"


class LunaLearningEngine:

    def __init__(self):
        self.progress = self.load_progress()

    def load_progress(self):
        if not PROGRESS_FILE.exists():
            return {
                "training_sessions": 0,
                "total_steps": 0,
                "history": []
            }

        try:
            with open(PROGRESS_FILE, "r", encoding="utf-8") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            return {
                "training_sessions": 0,
                "total_steps": 0,
                "history": []
            }

    def save_progress(self):
        PROGRESS_FILE.parent.mkdir(parents=True, exist_ok=True)

        temporary_file = PROGRESS_FILE.with_suffix(".tmp")

        with open(temporary_file, "w", encoding="utf-8") as file:
            json.dump(self.progress, file, indent=4)

        temporary_file.replace(PROGRESS_FILE)

    def record_training(self, steps, final_loss):
        """Record the results of a training session."""

        if steps <= 0:
            raise ValueError("Training steps must be positive.")

        if final_loss < 0:
            raise ValueError("Loss cannot be negative.")

        self.progress["training_sessions"] += 1
        self.progress["total_steps"] += steps

        self.progress["history"].append({
            "steps": steps,
            "final_loss": final_loss,
            "completed_at": datetime.now(timezone.utc).isoformat()
        })

        self.save_progress()

        return self.get_statistics()

    def get_statistics(self):
        return {
            "training_sessions": self.progress["training_sessions"],
            "total_steps": self.progress["total_steps"],
            "latest_session": (
                self.progress["history"][-1]
                if self.progress["history"]
                else None
            )
        }


if __name__ == "__main__":

    luna = LunaLearningEngine()

    print("LUNA LEARNING ENGINE")
    print("--------------------")
    print("Training statistics:", luna.get_statistics())
