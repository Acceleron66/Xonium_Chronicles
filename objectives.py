"""
The Xonium Chronicles
objectives.py

Stores and manages player objectives.
"""


class Objective:

    def __init__(self, title, description=""):

        self.title = title
        self.description = description
        self.completed = False

    # ==========================================
    # Complete Objective
    # ==========================================

    def complete(self):

        self.completed = True

    # ==========================================
    # Display
    # ==========================================

    def display(self):

        symbol = "✓" if self.completed else "□"

        print(f"{symbol} {self.title}")

        if self.description:

            print(f"   {self.description}")


# ==================================================
# Objective Manager
# ==================================================

class ObjectiveManager:

    def __init__(self):

        self.objectives = []

    # ==========================================
    # Add Objective
    # ==========================================

    def add(self, title, description=""):

        self.objectives.append(
            Objective(title, description)
        )

    # ==========================================
    # Complete Objective
    # ==========================================

    def complete(self, title):

        for objective in self.objectives:

            if objective.title.lower() == title.lower():

                if not objective.completed:

                    objective.complete()

                    print(f"\nObjective Complete: {objective.title}")

                return

        print("Objective not found.")

    # ==========================================
    # Remove Objective
    # ==========================================

    def remove(self, title):

        self.objectives = [

            obj for obj in self.objectives

            if obj.title.lower() != title.lower()

        ]

    # ==========================================
    # Check Completion
    # ==========================================

    def is_complete(self, title):

        for objective in self.objectives:

            if objective.title.lower() == title.lower():

                return objective.completed

        return False

    # ==========================================
    # Clear Objectives
    # ==========================================

    def clear(self):

        self.objectives.clear()

    # ==========================================
    # Count
    # ==========================================

    def count(self):

        return len(self.objectives)

    # ==========================================
    # Remaining
    # ==========================================

    def remaining(self):

        total = 0

        for objective in self.objectives:

            if not objective.completed:

                total += 1

        return total

    # ==========================================
    # Display
    # ==========================================

    def show(self):

        print()

        print("=" * 45)
        print("OBJECTIVES")
        print("=" * 45)

        if len(self.objectives) == 0:

            print("No active objectives.")

            return

        for objective in self.objectives:

            objective.display()

        print()

        print(
            f"Completed: {self.count() - self.remaining()}/{self.count()}"
        )


# ==================================================
# Test
# ==================================================

if __name__ == "__main__":

    objectives = ObjectiveManager()

    objectives.add(
        "Attend Science",
        "Go to Mr Grey's lesson."
    )

    objectives.add(
        "Speak to Max",
        "Find Max after class."
    )

    objectives.add(
        "Collect Competition Leaflet"
    )

    objectives.show()

    objectives.complete("Speak to Max")

    print()

    objectives.show()