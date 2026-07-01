"""
The Xonium Chronicles
characters.py

Stores all information about characters.
"""


class Character:

    def __init__(self, name, description):

        self.name = name
        self.description = description

        self.met = False

        self.relationship = 0

        self.dialogue = []

    # ==========================================
    # Meet Character
    # ==========================================

    def meet(self):

        self.met = True

    # ==========================================
    # Relationship
    # ==========================================

    def change_relationship(self, amount):

        self.relationship += amount

    def relationship_status(self):

        if self.relationship >= 25:
            return "Best Friend"

        elif self.relationship >= 10:
            return "Friend"

        elif self.relationship >= 0:
            return "Neutral"

        elif self.relationship >= -10:
            return "Dislikes You"

        else:
            return "Enemy"

    # ==========================================
    # Dialogue
    # ==========================================

    def add_dialogue(self, line):

        self.dialogue.append(line)

    def speak(self):

        if len(self.dialogue) == 0:

            print(f"{self.name} has nothing to say.")

            return

        print()

        print(self.name)

        print("-" * len(self.name))

        for line in self.dialogue:

            print(line)

    # ==========================================
    # Display
    # ==========================================

    def show(self):

        print()

        print("=" * 40)

        print(self.name)

        print("=" * 40)

        if self.met:

            print("Status :", self.relationship_status())

            print()

            print(self.description)

        else:

            print("You haven't met this character yet.")

        print()


# ==================================================
# Character Database
# ==================================================

class CharacterManager:

    def __init__(self):

        self.characters = {

            "Zach":
            Character(
                "Zach",
                "A young inventor with a fascination for science and electronics."
            ),

            "Max":
            Character(
                "Max",
                "A gifted engineer and Zach's closest friend."
            ),

            "Mr Grey":
            Character(
                "Mr Grey",
                "The science teacher who first introduces Xonium."
            ),

            "Mr Patel":
            Character(
                "Mr Patel",
                "Owner of the electronics stall in the marketplace."
            ),

            "Berrek":
            Character(
                "Berrek",
                "Information unknown."
            ),

            "Genesis":
            Character(
                "Genesis",
                "Information unknown."
            ),

            "Anabara":
            Character(
                "Anabara",
                "Information unknown."
            )

        }

    # ==========================================
    # Get Character
    # ==========================================

    def get(self, name):

        return self.characters.get(name)

    # ==========================================
    # Meet Character
    # ==========================================

    def meet(self, name):

        if name in self.characters:

            self.characters[name].meet()

    # ==========================================
    # Display All
    # ==========================================

    def show_all(self):

        print()

        print("=" * 50)
        print("CHARACTERS")
        print("=" * 50)

        for character in self.characters.values():

            if character.met:

                print(f"✓ {character.name}")

            else:

                print(f"? {character.name}")

    # ==========================================
    # Display One
    # ==========================================

    def inspect(self, name):

        if name in self.characters:

            self.characters[name].show()

        else:

            print("Unknown character.")