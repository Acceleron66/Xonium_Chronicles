# ============================================================
# ENGINE.PY
# The Xonium Chronicles
# Game Engine (Version 1.0 Alpha)
# ============================================================

from locations import LOCATIONS
from battle import Battle
from savegame import save_game, load_game
from save_manager import *
from player import *
from battle import *


    

def new_game(self):

    self.player.name = input("Enter your name: ")

    self.choose_book()

    self.start_chapter_one()


    
class GameEngine:

    # ========================================================
    # SAVE
    # ========================================================

    def save(self):

        self.save_manager.show_slots()

        slot = int(input("\nSave to slot (1-3): "))

        self.save_manager.save(
            self.player,
            slot
        )
    # ========================================================
    # INITIALISE GAME
    # ========================================================

    def update_story(self):

            # -----------------------------
            # CHAPTER 1
            # -----------------------------

            if self.chapter == 1:

                if self.player.location == "Science Classroom":
                    self.player.objectives.complete("Attend Science")

                if self.player.location == "Max's Workshop":
                    self.player.objectives.complete("Visit Max's Workshop")

                if self.player.location == "Electronics Stall":
                    self.player.objectives.complete("Buy a Servo Motor")

                if self.player.location == "Home":

                    if self.player.objectives.is_complete("Buy a Servo Motor"):

                        self.player.objectives.complete("Return Home")

                if self.player.objectives.is_complete("Return Home"):

                    self.start_chapter_two()

        # -----------------------------
        # CHAPTER 2
        # -----------------------------

            elif self.chapter == 2:

                if self.player.location == "Max's Workshop":

                    self.player.objectives.complete("Meet Max")

                installed = all(self.robot_parts.values())

                if installed:

                    self.player.objectives.complete("Collect Parts")

                if self.player.objectives.is_complete("Build the Robot"):

                    self.start_chapter_three()

    # ========================================================
    # CHAPTER TWO
    # ========================================================

    def __init__(self, player):

        self.player = player

        self.running = True

        self.chapter = 1

        self.robot_parts = {
            "robot chassis": False,
            "servo motor": False,
            "circuit board": False,
            "battery pack": False
        }

        self.save_manager = SaveManager()

        # Dictionary of commands
        self.commands = {

            "help": self.help,

            "look": self.look,

            "go": self.go,

            "move": self.go,

            "walk": self.go,

            "take": self.take,

            "get": self.take,

            "talk": self.talk,

            "speak": self.talk,

            "battle": self.start_test_battle,

            "inventory": self.inventory,

            "inv": self.inventory,

            "stats": self.player.show_stats,

            "health": self.player.show_health,

            "items": self.inventory,

            "use": self.use,

            "notes": self.notes,

            "objectives": self.objectives,

            "quests": self.objectives,

            "books": self.books,

            "save": self.save,

            "load": self.load,

            "quit": self.quit,

            "build": self.build_robot,
        }

    # ========================================================
    # START GAME
    # ========================================================

    def start(self):

        print("=" * 60)
        print("THE XONIUM CHRONICLES")
        print("=" * 60)

        self.choose_book()

        self.start_chapter_one()

        self.look()

        self.game_loop()
    def start_test_battle(self):

            enemy = Enemy(

                "Security Drone",

                40,

                10

            )

            battle = Battle(

                self.player,

                enemy

            )

            battle.start()
    # ========================================================
    # BOOK SELECT
    # ========================================================

    def choose_book(self):

        books = {

            "1": ("The S-WATCH", "Home"),

            "2": ("Mission Citrus", "Cephalon"),

            "3": ("Project: Black Hole", "Sanctuary"),

            "4": ("Mercillus", "England"),

            "5": ("Cephalon", "Cephalon"),

            "6": ("Project: Genesis", "The Crib"),

            "7": ("Operation: Sunrise", "Galaxy 1")
        }

        print()

        print("Choose a Book")

        print("-" * 40)

        for number, (title, _) in books.items():

            print(f"{number}. {title}")

        while True:

            choice = input("\n> ").strip()

            if choice in books:

                title, location = books[choice]

                self.player.book = int(choice)

                self.player.location = location

                print(f"\nLoading {title}...")

                return

            print("Please enter a number from 1-7.")

    # ========================================================
    # MAIN GAME LOOP
    # ========================================================

    def game_loop(self):

        while self.running:

            command = input("\n> ").strip()

            if command == "":
                continue

            self.process_command(command)

    # ========================================================
    # PROCESS COMMAND
    # ========================================================

    def process_command(self, command):

        words = command.lower().split()

        action = words[0]

        target = " ".join(words[1:])

        if action in self.commands:

            command_function = self.commands[action]

            try:

                if target:

                    command_function(target)

                else:

                    command_function()

            except TypeError:

                print("That command needs more information.")

        else:

            print()

            print("Unknown command.")

            print("Type 'help' for a list of commands.")


    def quit(self):

        print("\nThanks for playing!")

        self.running = False
    # ========================================================
    # HELP
    # ========================================================

    def help(self):

        print("\n" + "=" * 60)
        print("AVAILABLE COMMANDS")
        print("=" * 60)

        print("look")
        print("go <location>")
        print("take <item>")
        print("talk <person>")
        print("use <item>")
        print("inventory")
        print("notes")
        print("stats")
        print("objectives")
        print("health")
        print("books")
        print("save")
        print("load")
        print("quit")

    # ========================================================
    # LOOK
    # ========================================================

    def look(self):

        location = LOCATIONS.get(self.player.location)

        if location is None:

            print("This location doesn't exist.")

            return

        print("\n" + "=" * 60)
        print(location.name)
        print("=" * 60)

        print(location.description)

        if location.characters:

            print("\nPeople Here:")

            for person in location.characters:

                print(f"  • {person}")

        if location.items:

            print("\nItems:")

            for item in location.items:

                print(f"  • {item}")

        if location.exits:

            print("\nExits:")

            for exit in location.exits:

                print(f"  • {exit}")

    # ========================================================
    # MOVE
    # ========================================================

    def go(self, destination):

        location = LOCATIONS.get(self.player.location)

        if location is None:

            print("Current location not found.")

            return

        destination = destination.lower()

        exits = {}

        for exit in location.exits:

            exits[exit.lower()] = exit

        if destination not in exits:

            print("You can't go there.")

            return

        self.player.location = exits[destination]

        self.look()

        self.update_story()

    # ========================================================
    # INVENTORY
    # ========================================================

    def inventory(self):

        print("\n" + "=" * 60)
        print("INVENTORY")
        print("=" * 60)

        if len(self.player.inventory.items) == 0:

            print("Your inventory is empty.")

            return

        for item in self.player.inventory.items:

            print(f"• {item}")

    # ========================================================
    # NOTEBOOK
    # ========================================================

    def notes(self):

        print("\n" + "=" * 60)
        print("NOTEBOOK")
        print("=" * 60)

        self.player.notebook.show()

        print("\nCommands")

        print("write")
        print("back")

        while True:

            command = input("\nNotes> ").strip().lower()

            if command == "back":

                return

            elif command == "write":

                print("\nEnter a note.")
                print("Leave a blank line to finish.\n")

                lines = []

                while True:

                    line = input()

                    if line == "":
                        break

                    lines.append(line)

                if lines:

                    note = "\n".join(lines)

                    self.player.notebook.add(note)

                    print("\nNote added.")

            else:

                print("Unknown notebook command.")

    # ========================================================
    # OBJECTIVES
    # ========================================================

    def objectives(self):

        print("\n" + "=" * 60)
        print("OBJECTIVES")
        print("=" * 60)

        self.player.objectives.show()

    # ========================================================
    # BOOKS
    # ========================================================

    def books(self):

        print("\nBooks")

        print("-----------------------")

        print("1 - The S-WATCH")

        print("2 - Mission Citrus")

        print("3 - Project: Black Hole")

        print("4 - Mercillus")

        print("5 - Cephalon")

        print("6 - Project: Genesis")

        print("7 - Operation: Sunrise")

    # ========================================================
    # LOAD
    # ========================================================

    def load(self):

        self.save_manager.show_slots()

        slot = int(input("\nLoad slot (1-3): "))

        player = self.save_manager.load(slot)

        if player is None:
            print("That slot is empty.")
            return

        self.player = player

        print(f"\nWelcome back, {player.name}!")

        self.look()
    # ========================================================
    # TAKE ITEM
    # ========================================================

    def take(self, item):

        location = LOCATIONS.get(self.player.location)

        if location is None:

            print("Location not found.")
            return

        for current_item in location.items:

            if current_item.lower() == item.lower():

                self.player.inventory.add(current_item)

                location.items.remove(current_item)

                print(f"You picked up {current_item}.")

                self.update_story()

                return

        print("That item isn't here.")

    # ========================================================
    # TALK
    # ========================================================

    def talk(self, person):

        location = LOCATIONS.get(self.player.location)

        if location is None:

            return

        for npc in location.characters:

            if npc.lower() == person.lower():

                self.npc_dialogue(npc)

                self.update_story()

                return

        print("That person isn't here.")

    # ========================================================
    # NPC DIALOGUE
    # ========================================================

    def npc_dialogue(self, npc):

        if npc == "Mr Grey":

            print()
            print('"Science is all about asking questions."')

            if self.chapter == 1:

                self.player.objectives.complete("Speak to Mr Grey")

        elif npc == "Max":

            if self.chapter == 1:

                print()
                print('"Come round tonight and we can design our robot."')

                self.player.objectives.complete("Meet Max")

            elif self.chapter == 2:

                print()
                print('"Let\'s get this robot finished before the competition."')

                self.player.objectives.complete("Meet Max")

        elif npc == "Mr Patel":

            print()
            print('"Looking for components today?"')

        elif npc == "Mum":

            print()
            print('"Don\'t stay out too late."')

        elif npc == "Dad":

            print()
            print('"Have you finished your homework?"')

        else:

            print()
            print(f"{npc} smiles.")

    # ========================================================
    # USE ITEM
    # ========================================================

    def use(self, item):

        # Check inventory manually

        found = None

        for inventory_item in self.player.inventory.items:

            if inventory_item.lower() == item.lower():
                found = inventory_item
                break

        if found is None:
            print("You don't have that item.")
            return

        item = item.lower()

        # -------------------------
        # PHONE
        # -------------------------

        if item == "phone":

            if self.chapter == 1:
                print("\nMessages")
                print("----------------------------")
                print("Mum:")
                print("Be home before dinner.")
                print()
                print("Dad:")
                print("Don't forget the competition.")

            elif self.chapter == 2:
                print("\nMessages")
                print("----------------------------")
                print("Max:")
                print("This Robot's going well.")
                print()
                print("Mr Grey:")
                print("Your homework is due tomorrow.")

            elif self.chapter == 3:
                print("\nMessages")
                print("----------------------------")
                print("Max:")
                print("Today's the day of the competition.")
                print()
                print("Dad:")
                print("Don't forget the competition.")
                self.player.objectives.complete("Watch the News")


            return

        # -------------------------
        # TOOLKIT
        # -------------------------

        if item == "toolkit":

            print("You check over your equipment.")

            return

        # -------------------------
        # ROBOT BUILDING
        # -------------------------

        if self.player.location != "Max's Workshop":

            print("You need to be in Max's Workshop to build the robot.")

            return

        if item == "robot chassis":

            if not self.robot_parts["robot chassis"]:

                self.robot_parts["robot chassis"] = True

                print("The robot chassis is assembled.")

                return

            print("The chassis is already fitted.")
            return

        if item == "servo motor":

            if not self.robot_parts["servo motor"]:

                self.robot_parts["servo motor"] = True

                print("Servo motor installed.")

                return

            print("That has already been installed.")
            return

        if item == "circuit board":

            if not self.robot_parts["circuit board"]:

                self.robot_parts["circuit board"] = True

                print("Circuit board installed.")

                return

            print("Already installed.")
            return

        if item == "battery pack":

            if not self.robot_parts["battery pack"]:

                self.robot_parts["battery pack"] = True

                print("Battery pack connected.")

                return

            print("Already installed.")
            return

        print("Nothing happens.")

    # ========================================================
    # BUILD ROBOT
    # ========================================================

    def build_robot(self):

        if self.player.location != "Max's Workshop":

            print("You need to be in Max's Workshop.")

            return

        missing = []

        for part in self.robot_parts:

            if not self.robot_parts[part]:

                missing.append(part)

        if missing:

            print("\nThe robot is still missing:")

            for part in missing:

                print(f" - {part.title()}")

            return

        print()
        print("You spend several hours tightening screws,")
        print("connecting wires and testing circuits.")
        print()
        print("The robot suddenly comes to life.")
        print()
        print("Its eyes glow blue.")
        print()
        print("Max grins.")
        print('"It works!"')

        self.player.objectives.complete("Build the Robot")

        self.update_story()

    # ========================================================
    # ROBOT STATUS
    # ========================================================

    def robot_status(self):

        print("\nCompetition Robot")
        print("-------------------------")

        for part, installed in self.robot_parts.items():

            if installed:

                print(f"[✓] {part.title()}")

            else:

                print(f"[ ] {part.title()}")
    # ========================================================
    # UPDATE STORY
    # ========================================================
    def start_chapter_one(self):

        self.player.chapter = 1

        self.player.objectives.clear()

        self.player.objectives.add(
            "Attend Science",
            "Go to the Science Classroom."
        )

        self.player.objectives.add(
            "Speak to Mr Grey",
            "Talk to your science teacher."
        )

        self.player.objectives.add(
            "Meet Max",
            "Talk to your best friend in the playground."
        )

        self.player.objectives.add(
            "Visit Max's Workshop",
            "Go to Max's Workshop in his house."
        )

        self.player.objectives.add(
            "Buy a Servo Motor",
            "Visit the Electronics Stall."
        )

        self.player.objectives.add(
            "Return Home",
            "Go home after shopping."
        )

        print("\nChapter 1 started.")


    def start_chapter_two(self):

        if self.player.chapter != 1:
            return

        self.chapter = 2

        print("\n" + "=" * 60)
        print("CHAPTER 2")
        print("BUILDING THE ROBOT")
        print("=" * 60)

        print("\nYou arrive home with your new electronics.")
        print("That evening, Max invites you to begin work on the")
        print("competition robot.")

        self.player.objectives.clear()

        self.player.objectives.add(
            "Meet Max",
            "Go to Max's Workshop."
        )

        self.player.objectives.add(
            "Collect Parts",
            "Install the robot components."
        )

        self.player.objectives.add(
            "Build the Robot",
            "Finish building the competition robot."
        )

    # ========================================================
    # CHAPTER THREE
    # ========================================================

    def start_chapter_three(self):

        if self.player.chapter != 2:
            return

        self.chapter = 3

        print("\n" + "=" * 60)
        print("CHAPTER 3")
        print("STRANGE NEWS")
        print("=" * 60)

        print()
        print("The robot is finally complete.")
        print("Later that evening...")
        print()
        print("Breaking News")
        print("----------------------------")
        print("Scientists have officially named the")
        print("new volcanic metal XONIUM.")
        print()
        print("Reports suggest that eruptions around")
        print("the world are becoming more frequent.")

        self.player.objectives.clear()

        self.player.objectives.add(
            "Watch the News",
            "Use your phone."
        )

        self.player.objectives.add(
            "Go to School",
            "Return tomorrow morning."
        )

    # ========================================================
    # GAME STATUS
    # ========================================================

    def status(self):

        print("\n" + "=" * 60)

        print("PLAYER STATUS")

        print("=" * 60)

        print(f"Book: {self.player.book}")

        print(f"Chapter: {self.chapter}")

        print(f"Location: {self.player.location}")

        print(f"Health: {self.player.health}")

        print(f"Lives: {self.player.lives}")

    # ========================================================
    # WHERE
    # ========================================================

    def where(self):

        print()

        print("Current Location")

        print("----------------")

        print(self.player.location)

    # ========================================================
    # DEBUG
    # ========================================================

    def debug(self):

        print()

        print("DEBUG INFORMATION")

        print("------------------------")

        print("Book:", self.player.book)

        print("Chapter:", self.chapter)

        print("Location:", self.player.location)

        print("Robot Parts")

        for part, value in self.robot_parts.items():

            print(f"{part:15} {value}")

    # ========================================================
    # QUIT
    # ========================================================

    def quit(self):

        print()

        answer = input("Save before quitting? (y/n): ").lower()

        if answer == "y":

            self.save()

        print()

        print("Thanks for playing!")

        self.running = False