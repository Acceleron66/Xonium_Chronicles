"""
The Xonium Chronicles
engine.py

Part 1
Simple game engine for Book 1: The S-WATCH
"""

from locations import LOCATIONS
from battle import Battle, Enemy
from savegame import save_menu


class GameEngine:

# ==================================================
# STORY PROGRESSION
# ==================================================

    def update_story(self):

        location = self.player.location

        # --------------------------
        # Chapter 1
        # --------------------------

        if self.chapter == 1:

            if location == "Science Classroom":
                self.player.objectives.complete("Attend Science")

            elif location == "Max's Workshop":
                self.player.objectives.complete("Visit Max's Workshop")

            elif location == "Electronics Stall":
                self.player.objectives.complete("Buy a Servo Motor")

            elif location == "Home":

                if self.player.objectives.is_complete("Return Home"):

                    self.start_chapter_two()

        # --------------------------
        # Chapter 2
        # --------------------------
        elif self.chapter == 2:

            if all(self.robot_parts.values()):

                self.player.objectives.complete("Build the Robot")

                print("\nThe robot powers on.")

                print("Its eyes glow blue.")

                print("\nCongratulations!")

                print("The competition robot is complete.")

        # ==================================================
    # CHAPTER TWO
    # ==================================================

    def start_chapter_two(self):

        self.chapter = 2

        print("\n" + "=" * 60)
        print("CHAPTER 2")
        print("BUILDING THE ROBOT")
        print("=" * 60)

        print("\nMax invites you to his workshop to begin building the competition robot.")

        self.player.objectives.clear()

        self.player.objectives.add(
            "Meet Max",
            "Go to Max's Workshop."
        )

        self.player.objectives.add(
            "Collect Parts",
            "Gather everything needed."
        )

        self.player.objectives.add(
            "Build the Robot",
            "Assemble the competition robot."
        )

        self.player.objectives.complete("Meet Max")


    def __init__(self, player):

        self.player = player
        self.running = True
        # Story progression
        self.chapter = 1

        # Robot construction
        self.robot_parts = {
            "servo motor": False,
            "circuit board": False,
            "battery pack": False,
            "robot chassis": False
        }

        # Starting location
        self.player.location = "Home"

    # ==================================================
    # Start Game
    # ==================================================

    def start(self):

        print("=" * 60)
        print("THE XONIUM CHRONICLES")
        print("=" * 60)

        print("\nBook 1: The S-WATCH\n")

        print("Type 'help' for a list of commands.")

        self.choose_book()
        # Starting objectives for Book 1
        self.player.objectives.clear()

        self.player.objectives.add(
            "Attend Science",
            "Go to the Science Classroom."
        )

        self.player.objectives.add(
            "Speak to Mr Grey",
            "Talk to Mr Grey after the lesson."
        )

        self.player.objectives.add(
            "Meet Max",
            "Speak to Max in the Playground."
        )

        self.player.objectives.add(
            "Visit Max's Workshop",
            "Go to Max's Workshop."
        )

        self.player.objectives.add(
            "Buy a Servo Motor",
            "Visit Mr Patel's Electronics Stall."
        )

        self.player.objectives.add(
            "Return Home",
            "Go back to your workshop."
        )

        self.game_loop()

    # ==================================================
    # Main Loop
    # ==================================================

    def game_loop(self):

        while self.running:

            command = input("\n> ").strip().lower()

            self.process_command(command)

    # ==================================================
    # Command Parser
    # ==================================================

    def process_command(self, command):

        if command == "":
            return

        words = command.split()

        action = words[0]

        target = ""

        if len(words) > 1:
            target = " ".join(words[1:])

        # ---------- Basic ----------

        if action == "help":
            self.help()

        elif action == "look":
            self.look()

        elif action == "go":
            self.go(target)

        elif action == "talk":
            self.talk(target)

        elif action == "inventory":
            self.player.inventory.show()

        elif action == "notes":
            self.player.notebook.show()

        elif action == "stats":
            self.player.show_stats()

        elif action == "health":
            self.player.show_health()

        elif action == "characters":
            self.player.show_relationships()

        elif action == "objectives":
            self.player.objectives.show()

        elif action == "save":
            save_menu(self.player)

        # ---------- These are completed in Part 2 ----------

        elif action == "take":
            self.take(target)

        elif action == "drop":
            self.drop(target)

        elif action == "use":
            self.use(target)

        elif action == "battle":
            self.start_test_battle()

        elif action == "quit":
            self.quit()

        elif action == "books":
            self.books()

        else:

            print("Unknown command.")
            print("Type 'help' for help.")



    # ==================================================
    # LOOK
    # ==================================================

    def look(self):

        location = LOCATIONS.get(self.player.location)

        if location:

            location.show()

        else:

            print("You seem to be nowhere...")

    # ==================================================
    # GO
    # ==================================================

    def go(self, destination):

        if destination == "":

            print("Go where?")

            return

        current = LOCATIONS.get(self.player.location)

        if current is None:

            print("Current location missing.")

            return

        exits = [x.lower() for x in current.exits]

        if destination.lower() not in exits:

            print("You can't go there.")

            return

        destination_name = None

        for exit_name in current.exits:

            if exit_name.lower() == destination.lower():

                destination_name = exit_name

                break

        self.player.location = destination_name

        print(f"\nYou travel to {destination_name}.")

        self.look()
        self.update_story()

    # ==================================================
    # TALK
    # ==================================================

    def talk(self, person):

        if person == "":

            print("Talk to who?")

            return

        current = LOCATIONS.get(self.player.location)

        if current is None:

            return

        found = False

        for character in current.characters:

            if character.lower() == person.lower():

                print()

                print(f"You talk to {character}.")

                if character == "Mr Grey":

                    print('"Science is everywhere if you know where to look."')

                    self.player.objectives.complete("Speak to Mr Grey")

                elif character == "Max":

                    print('"Ready to build the competition robot?"')

                    self.player.objectives.complete("Meet Max")

                elif character == "Mr Patel":

                    print('"I\'ve just had a delivery of new electronics."')

                elif character == "Dad":

                    print('"Remember to be home before dinner."')

                elif character == "Mum":

                    print('"Don\'t forget your phone!"')

                found = True
                break

        if not found:

            print("They aren't here.")

    # ==================================================
    # HELP
    # ==================================================

    def help(self):

        print()

        print("=" * 50)
        print("COMMANDS")
        print("=" * 50)

        print("look              Look around")
        print("go <place>        Move somewhere")
        print("talk <person>     Talk to someone")
        print("take <item>       Pick up an item")
        print("drop <item>       Drop an item")
        print("use <item>        Use an item")
        print("inventory         View inventory")
        print("notes             Open notebook")
        print("objectives        View objectives")
        print("characters        View characters")
        print("stats             View player stats")
        print("health            View health")
        print("battle            Start a test battle")
        print("save              Save the game")
        print("quit              Exit the game")
        print("books             Choose another book")

    # ==================================================
    # PLACEHOLDERS
    # (Completed in Part 2)
    # ==================================================

    def take(self, item):
        pass

    def drop(self, item):
        pass

    def use(self, item):
        pass

    def start_test_battle(self):
        pass

    def quit(self):
        pass
    # ==================================================
    # TAKE
    # ==================================================

    def take(self, item):

        if item == "":

            print("Take what?")
            return

        location = LOCATIONS.get(self.player.location)

        if location is None:
            return

        for current_item in location.items:

            if current_item.lower() == item.lower():

                self.player.add_item(current_item)

                location.items.remove(current_item)

                print(f"You picked up {current_item}.")

                return

        print("That item isn't here.")

    # ==================================================
    # DROP
    # ==================================================

    def drop(self, item):

        if item == "":

            print("Drop what?")
            return

        if not self.player.has_item(item):

            print("You don't have that.")

            return

        self.player.remove_item(item)

        location = LOCATIONS.get(self.player.location)

        if location:

            location.items.append(item.title())

        print(f"You dropped {item.title()}.")

    # ==================================================
# USE
# ==================================================

def use(self, item):

    item = item.lower()

    if not self.player.has_item(item):

        print("You don't have that item.")

        return

    # ------------------------

    if item == "servo motor":

        if self.player.location != "Max's Workshop":

            print("You should install this in Max's workshop.")

            return

        self.robot_parts["servo motor"] = True

        print("Servo motor installed.")

    # ------------------------

    elif item == "circuit board":

        if self.player.location != "Max's Workshop":

            print("You should install this in Max's workshop.")

            return

        self.robot_parts["circuit board"] = True

        print("Circuit board installed.")

    # ------------------------

    elif item == "battery pack":

        if self.player.location != "Max's Workshop":

            print("You should install this in Max's workshop.")

            return

        self.robot_parts["battery pack"] = True

        print("Battery pack installed.")

    # ------------------------

    elif item == "robot chassis":

        if self.player.location != "Max's Workshop":

            print("You should build the robot in Max's workshop.")

            return

        self.robot_parts["robot chassis"] = True

        print("Robot chassis assembled.")

    # ------------------------

    elif item == "phone":

        print("\nMessages")

        print("----------------")

        print("Mum:")
        print("Don't forget to come home for dinner.")

    # ------------------------

    elif item == "toolkit":

        print("You tighten a few loose screws.")

    # ------------------------

    else:

        print("Nothing happens.")

    self.update_story()

    # ==================================================
    # TEST BATTLE
    # ==================================================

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

    # ==================================================
    # QUIT
    # ==================================================

    def quit(self):

        answer = input("Quit the game? (y/n): ")

        if answer.lower().startswith("y"):

            self.running = False

            print("\nGoodbye!")
    # ==================================================
    # BOOK SELECT
    # ==================================================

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

        print("\n" + "=" * 50)
        print("BOOK SELECT")
        print("=" * 50)

        for number, (title, _) in books.items():
            print(f"{number}. {title}")

        while True:

            choice = input("\nChoose a book (1-7): ").strip()

            if choice in books:

                title, start_location = books[choice]

                self.player.book = int(choice)
                self.player.location = start_location

                print(f"\nLoading {title}...")

                self.look()

                return

            print("Invalid choice.")

    # ==================================================
    # BOOKS COMMAND
    # ==================================================

    def books(self):

        print("\n" + "=" * 50)
        print("BOOKS")
        print("=" * 50)

        print("1. The S-WATCH")
        print("2. Mission Citrus")
        print("3. Project: Black Hole")
        print("4. Mercillus")
        print("5. Cephalon")
        print("6. Project: Genesis")
        print("7. Operation: Sunrise")

        choice = input("\nLoad another book? (1-7 or Enter): ").strip()

        if choice == "":
            return

        books = {
            "1": "Home",
            "2": "Cephalon",
            "3": "Sanctuary",
            "4": "England",
            "5": "Cephalon",
            "6": "The Crib",
            "7": "Galaxy 1"
        }

        if choice in books:

            self.player.book = int(choice)
            self.player.location = books[choice]

            print("\nBook loaded.")

            self.look()

        else:

            print("Invalid choice.")