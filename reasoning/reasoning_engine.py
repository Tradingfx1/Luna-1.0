
"""
LUNA 1.0 - REASONING ENGINE
Task analysis and structured planning foundation.
"""

class LunaReasoning:

    def analyze_task(self, task):
        """Analyze a task and identify its requirements."""

        if not isinstance(task, str) or not task.strip():
            raise ValueError("Please provide a task.")

        return {
            "task": task.strip(),
            "word_count": len(task.split()),
            "requirements": self.extract_requirements(task),
            "status": "analyzed"
        }

    def extract_requirements(self, task):
        """Identify basic action words in a task."""

        action_words = [
            "create", "build", "write", "research",
            "find", "analyze", "compare", "organize",
            "calculate", "explain", "design", "fix"
        ]

        words = task.lower().split()

        return [
            word.strip(".,!?")
            for word in words
            if word.strip(".,!?") in action_words
        ]

    def create_plan(self, task):
        """Create a basic structured task plan."""

        analysis = self.analyze_task(task)

        return {
            "goal": analysis["task"],
            "steps": [
                "Understand the requested outcome.",
                "Identify the information and tools required.",
                "Break the task into manageable actions.",
                "Execute authorized actions.",
                "Check the results.",
                "Report completion to the owner."
            ],
            "status": "plan_created"
        }


if __name__ == "__main__":

    luna = LunaReasoning()

    plan = luna.create_plan(
        "Research and compare artificial intelligence models."
    )

    print("LUNA REASONING ENGINE")
    print("---------------------")
    print("Goal:", plan["goal"])

    for number, step in enumerate(plan["steps"], start=1):
        print(f"{number}. {step}")
