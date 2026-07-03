"""
The Xonium Chronicles
notebook.py

Stores clues, notes and objectives collected by the player.
"""


class Notebook:

    def __init__(self):

        self.notes = []

        self.clues = []

        self.objectives = []

    # ==========================================
    # NOTES
    # ==========================================

    def add_note(self, note):

        if note not in self.notes:

            self.notes.append(note)

    def remove_note(self, note):

        if note in self.notes:

            self.notes.remove(note)

    # ==========================================
    # CLUES
    # ==========================================

    def add_clue(self, clue):

        if clue not in self.clues:

            self.clues.append(clue)

    def remove_clue(self, clue):

        if clue in self.clues:

            self.clues.remove(clue)

    # ==========================================
    # OBJECTIVES
    # ==========================================

    def add_objective(self, objective):

        if objective not in self.objectives:

            self.objectives.append(objective)

    def complete_objective(self, objective):

        if objective in self.objectives:

            self.objectives.remove(objective)

    # ==========================================
    # DISPLAY
    # ==========================================

    def show(self):

        print("\n" + "=" * 50)
        print("                NOTEBOOK")
        print("=" * 50)

        # --------------------
        # Objectives
        # --------------------

        print("\nOBJECTIVES\n")

        if self.objectives:

            for i, objective in enumerate(self.objectives, 1):

                print(f"{i}. {objective}")

        else:

            print("No current objectives.")

        # --------------------
        # Clues
        # --------------------

        print("\nCLUES\n")

        if self.clues:

            for i, clue in enumerate(self.clues, 1):

                print(f"{i}. {clue}")

        else:

            print("No clues collected.")

        # --------------------
        # Notes
        # --------------------

        print("\nNOTES\n")

        if self.notes:

            for i, note in enumerate(self.notes, 1):

                print(f"{i}. {note}")

        else:

            print("No notes written.")

        print("\n" + "=" * 50)
        print("Type 'exit' to close the notebook.")
        print("=" * 50)

        while True:

            command = input("Notebook> ").lower().strip()

            if command in ("exit", "close", "back", "quit"):

                break

            elif command == "help":

                print("\nCommands:")
                print("exit  - Close notebook")
                print("help  - Show commands")

            else:

                print("Unknown command. Type 'help'.")

    # ============================================================
    # ADD NOTE
    # ============================================================

    def add(self, note):

        if note not in self.notes:

            self.notes.append(note)

            print(f'Notebook updated: "{note}"')
