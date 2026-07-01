"""
The Xonium Chronicles
player.py

Stores all information about the player.
"""

from objectives import ObjectiveManager
from inventory import Inventory
from notebook import Notebook


class Player:

    def __init__(self, name):

        # --------------------
        # Basic Information
        # --------------------
        self.objectives = ObjectiveManager()
        
        self.name = name

        # --------------------
        # Health
        # --------------------

        self.max_health = 100
        self.health = 100

        self.lives = 3

        # --------------------
        # Money
        # --------------------

        self.money = 50

        # --------------------
        # Statistics
        # --------------------

        self.engineering = 7
        self.logic = 7
        self.strength = 5
        self.charisma = 5

        # --------------------
        # Progress
        # --------------------

        self.book = 1
        self.chapter = 1

        self.location = "Science Classroom"

        # --------------------
        # Systems
        # --------------------

        self.inventory = Inventory()
        self.notebook = Notebook()

        # --------------------
        # Relationships
        # --------------------

        self.relationships = {
            "Max": 0,
            "Berrek": 0,
            "Genesis": 0,
            "Anabara": 0
        }

        # --------------------
        # Story Flags
        # --------------------

        self.flags = {}

    # ==========================================================
    # HEALTH
    # ==========================================================

    def take_damage(self, amount):

        self.health -= amount

        if self.health <= 0:
            self.lose_life()

    def heal(self, amount):

        self.health += amount

        if self.health > self.max_health:
            self.health = self.max_health

    def lose_life(self):

        self.lives -= 1

        if self.lives > 0:

            print("\nYou lost a life!")

            self.health = self.max_health

        else:

            print("\nGame Over.")

    # ==========================================================
    # MONEY
    # ==========================================================

    def earn_money(self, amount):

        self.money += amount

    def spend_money(self, amount):

        if self.money >= amount:

            self.money -= amount
            return True

        return False

    # ==========================================================
    # RELATIONSHIPS
    # ==========================================================

    def change_relationship(self, character, amount):

        if character in self.relationships:

            self.relationships[character] += amount

    # ==========================================================
    # STORY FLAGS
    # ==========================================================

    def set_flag(self, flag):

        self.flags[flag] = True

    def has_flag(self, flag):

        return self.flags.get(flag, False)

    # ==========================================================
    # DISPLAY METHODS
    # ==========================================================

    def show_health(self):

        print("\n========== HEALTH ==========")
        print(f"Health : {self.health}/{self.max_health}")
        print(f"Lives  : {'♥' * self.lives}")

    def show_stats(self):

        print("\n========== PLAYER ==========")

        print(f"Name         : {self.name}")
        print(f"Engineering  : {self.engineering}")
        print(f"Logic        : {self.logic}")
        print(f"Strength     : {self.strength}")
        print(f"Charisma     : {self.charisma}")

        print()

        print(f"Money        : £{self.money}")

        print()

        print(f"Book         : {self.book}")
        print(f"Chapter      : {self.chapter}")

        print()

        print(f"Location     : {self.location}")

    def show_relationships(self):

        print("\n========== CHARACTERS ==========\n")

        for person, value in self.relationships.items():

            if value >= 20:
                status = "Best Friend"

            elif value >= 10:
                status = "Friend"

            elif value >= 0:
                status = "Neutral"

            elif value >= -10:
                status = "Dislikes You"

            else:
                status = "Enemy"

            print(f"{person:10} : {status}")

    # ==========================================================
    # LOCATION
    # ==========================================================

    def move_to(self, location):

        self.location = location

    # ==========================================================
    # INVENTORY SHORTCUTS
    # ==========================================================

    def add_item(self, item):

        self.inventory.add(item)

    def remove_item(self, item):

        self.inventory.remove(item)

    def has_item(self, item):

        return self.inventory.has(item)

    # ==========================================================
    # NOTEBOOK SHORTCUTS
    # ==========================================================

    def add_clue(self, clue):

        self.notebook.add_clue(clue)

    def add_note(self, note):

        self.notebook.add_note(note)

    # ==========================================================
    # SAVE SUPPORT
    # ==========================================================

    def to_dict(self):

        return {

            "name": self.name,

            "health": self.health,
            "max_health": self.max_health,
            "lives": self.lives,

            "money": self.money,

            "engineering": self.engineering,
            "logic": self.logic,
            "strength": self.strength,
            "charisma": self.charisma,

            "book": self.book,
            "chapter": self.chapter,

            "location": self.location,

            "relationships": self.relationships,

            "flags": self.flags,

            "inventory": self.inventory.items,

            "notes": self.notebook.notes,

            "clues": self.notebook.clues

        }

    @classmethod
    def from_dict(cls, data):

        player = cls(data["name"])

        player.health = data["health"]
        player.max_health = data["max_health"]
        player.lives = data["lives"]

        player.money = data["money"]

        player.engineering = data["engineering"]
        player.logic = data["logic"]
        player.strength = data["strength"]
        player.charisma = data["charisma"]

        player.book = data["book"]
        player.chapter = data["chapter"]

        player.location = data["location"]

        player.relationships = data["relationships"]

        player.flags = data["flags"]

        player.inventory.items = data["inventory"]

        player.notebook.notes = data["notes"]

        player.notebook.clues = data["clues"]

        return player