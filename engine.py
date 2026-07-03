# ============================================================
# ENGINE.PY
# The Xonium Chronicles
# Game Engine (Version 1.0 Alpha)
# Book 1: The S-WATCH (25 parts)
# ============================================================

from inspect import INSPECTIONS
from time import sleep
from locations import LOCATIONS
from battle import Battle
from savegame import save_game, load_game
from save_manager import *
from player import *
from battle import *
from typewriter import typewriter_print

    

def new_game(self):

    self.player.name = input("Enter your name: ")

    self.choose_book()

    self.start_part_one()


    
class GameEngine:
    # ========================================================
    # inspect
    # ========================================================
    def inspect(self):

        if not self.inspect_unlocked:

            typewriter_print("You haven't learned how to inspect your surroundings yet.")
            return

        room = INSPECTIONS.get(self.player.location)

        if room is None:

            typewriter_print("Nothing unusual catches your attention.")
            return

        typewriter_print(room["description"])

        new_notes = 0

        for note in room["notes"]:

            if note not in self.player.notebook.notes:

                self.player.notebook.add(note)
                new_notes += 1

        if new_notes:

            typewriter_print(f"\n{new_notes} observation(s) added to your notebook.")

        else:

            typewriter_print("\nYou've already recorded everything here.")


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
    def unlock_inspect(self):

        if self.inspect_unlocked:
            return

        self.inspect_unlocked = True

        print("\n" + "=" * 60)
        print("NEW ABILITY UNLOCKED")
        print("=" * 60)
        print("Inspect")
        print()
        print("Type:")
        print("inspect")
        print()
        print("to carefully investigate your surroundings.")
        print("New observations will be written into your notebook.")

    def check_objectives_complete(self):
        """Check if all objectives for current part are complete"""
        if self.player.objectives.are_all_complete():
            self.progress_to_next_part()

    def update_story(self):
        """Update story based on location and trigger part progression"""
        self.check_objectives_complete()

    def progress_to_next_part(self):
        """Move to the next part and display transition"""
        next_part = self.part + 1
        
        if next_part == 2:
            self.start_part_two()
        elif next_part == 3:
            self.start_part_three()
        elif next_part == 4:
            self.start_part_four()
        elif next_part == 5:
            self.start_part_five()
        elif next_part == 6:
            self.start_part_six()
        elif next_part == 7:
            self.start_part_seven()
        elif next_part == 8:
            self.start_part_eight()
        elif next_part == 9:
            self.start_part_nine()
        elif next_part == 10:
            self.start_part_ten()
        elif next_part == 11:
            self.start_part_eleven()
        elif next_part == 12:
            self.start_part_twelve()
        elif next_part == 13:
            self.start_part_thirteen()
        elif next_part == 14:
            self.start_part_fourteen()
        elif next_part == 15:
            self.start_part_fifteen()
        elif next_part == 16:
            self.start_part_sixteen()
        elif next_part == 17:
            self.start_part_seventeen()
        elif next_part == 18:
            self.start_part_eighteen()
        elif next_part == 19:
            self.start_part_nineteen()
        elif next_part == 20:
            self.start_part_twenty()
        elif next_part == 21:
            self.start_part_twentyone()
        elif next_part == 22:
            self.start_part_twentytwo()
        elif next_part == 23:
            self.start_part_twentythree()
        elif next_part == 24:
            self.start_part_twentyfour()
        elif next_part == 25:
            self.start_part_twentyfive()
        elif next_part > 25:
            self.book_one_complete()

    # ========================================================
    # part INITIALISATION
    # ========================================================

    def __init__(self, player):

        self.inspect_unlocked = False

        self.player = player

        self.running = True

        self.part = 1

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

            "inspect" : self.inspect,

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

        typewriter_print("=" * 60)
        typewriter_print("THE XONIUM CHRONICLES")
        typewriter_print("=" * 60)
        print()
        typewriter_print("Book 1: The S-WATCH")
        typewriter_print("=" * 60)

        self.choose_book()

        self.start_part_eleven()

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

        typewriter_print("Choose a Book")

        typewriter_print("-" * 40)

        for number, (title, _) in books.items():

            typewriter_print(f"{number}. {title}")

        while True:

            choice = input("\n> ").strip()

            if choice in books:

                title, location = books[choice]

                self.player.book = int(choice)

                self.player.location = location

                typewriter_print(f"Loading {title}...")
                
                # Check if player wants to use debug mode
                debug_choice = input("\nStart from part 2 (debug/demo)? (y/n): ").strip().lower()
                if debug_choice == "y":
                    self.start_part_two_debug()
                    return

                return

            typewriter_print("Please enter a number from 1-7.")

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

                typewriter_print("That command needs more information.")

        else:

            print()

            typewriter_print("Unknown command.")

            typewriter_print("Type 'help' for a list of commands.")


    def quit(self):

        typewriter_print("\nThanks for playing!")

        self.running = False
    # ========================================================
    # HELP
    # ========================================================

    def help(self):

        typewriter_print("\n" + "=" * 60)
        typewriter_print("AVAILABLE COMMANDS")
        typewriter_print("=" * 60)

        typewriter_print("look")
        typewriter_print("go <location>")
        typewriter_print("take <item>")
        typewriter_print("talk <person>")
        typewriter_print("use <item>")
        typewriter_print("inventory")
        typewriter_print("notes")
        typewriter_print("stats")
        typewriter_print("objectives")
        typewriter_print("health")
        typewriter_print("books")
        typewriter_print("save")
        typewriter_print("load")
        typewriter_print("quit")

    # ========================================================
    # LOOK
    # ========================================================

    def look(self):

        location = LOCATIONS.get(self.player.location)

        if location is None:

            typewriter_print("This location doesn\'texist.")

            return

        typewriter_print("\n" + "=" * 60)
        typewriter_print(location.name)
        typewriter_print("=" * 60)

        typewriter_print(location.description)

        if location.characters:

            typewriter_print("\nPeople Here:")

            for person in location.characters:

                typewriter_print(f"  • {person}")

        if location.items:

            typewriter_print("\nItems:")

            for item in location.items:

                typewriter_print(f"  • {item}")

        if location.exits:

            typewriter_print("\nExits:")

            for exit in location.exits:

                typewriter_print(f"  • {exit}")

    # ========================================================
    # MOVE
    # ========================================================

    def go(self, destination):

        location = LOCATIONS.get(self.player.location)

        if location is None:

            typewriter_print("Current location not found.")

            return

        destination = destination.lower()

        exits = {}

        for exit in location.exits:

            exits[exit.lower()] = exit

        if destination not in exits:

            typewriter_print("You can\'tgo there.")

            return

        self.player.location = exits[destination]

        self.look()

        if self.player.location == "Playground":
            if self.part == 2:
                self.player.objectives.complete("Meet Max at Playground")
                self.check_objectives_complete()

        elif self.player.location == "Electronics Stall":
            if self.part == 3:
                self.player.objectives.complete("Visit Electronics Market")
                self.check_objectives_complete()
                self.player.inventory.add("Servo Motor")
            elif self.part == 7:
                self.player.objectives.complete("Buy parts from Mr Patel")
                self.check_objectives_complete()
        elif self.player.location == "Home":
            if self.part == 4:
                self.player.objectives.complete("Return Home")
                self.check_objectives_complete()
        elif self.player.location == "Max's Workshop":
            if self.part == 5:
                self.player.objectives.complete("Go to Max's Workshop")
                self.check_objectives_complete()


    # ========================================================
    # INVENTORY
    # ========================================================

    def inventory(self):

        typewriter_print("\n" + "=" * 60)
        typewriter_print("INVENTORY")
        typewriter_print("=" * 60)

        if len(self.player.inventory.items) == 0:

            typewriter_print("Your inventory is empty.")

            return

        for item in self.player.inventory.items:

            typewriter_print(f"• {item}")

    # ========================================================
    # NOTEBOOK
    # ========================================================

    def notes(self):

        typewriter_print("\n" + "=" * 60)
        typewriter_print("NOTEBOOK")
        typewriter_print("=" * 60)

        self.player.notebook.show()

        typewriter_print("\nCommands")

        typewriter_print("write")
        typewriter_print("back")

        while True:

            command = input("\nNotes> ").strip().lower()

            if command == "back":

                return

            elif command == "write":

                typewriter_print("\nEnter a note.")
                typewriter_print("Leave a blank line to finish.\n")

                lines = []

                while True:

                    line = input()

                    if line == "":
                        break

                    lines.append(line)

                if lines:

                    note = "\n".join(lines)

                    self.player.notebook.add(note)

                    typewriter_print("\nNote added.")

            else:

                typewriter_print("Unknown notebook command.")

    # ========================================================
    # OBJECTIVES
    # ========================================================

    def objectives(self):

        typewriter_print("\n" + "=" * 60)
        typewriter_print(f"part {self.part} OBJECTIVES")
        typewriter_print("=" * 60)

        self.player.objectives.show()

    # ========================================================
    # BOOKS
    # ========================================================

    def books(self):

        typewriter_print("\nBooks in The Xonium Chronicles")

        typewriter_print("-----------------------")

        typewriter_print("1 - The S-WATCH (Current)")

        typewriter_print("2 - Mission Citrus (Locked)")

        typewriter_print("3 - Project: Black Hole (Locked)")

        typewriter_print("4 - Mercillus (Locked)")

        typewriter_print("5 - Cephalon (Locked)")

        typewriter_print("6 - Project: Genesis (Locked)")

        typewriter_print("7 - Operation: Sunrise (Locked)")

    # ========================================================
    # LOAD
    # ========================================================

    def load(self):

        self.save_manager.show_slots()

        slot = int(input("\nLoad slot (1-3): "))

        player = self.save_manager.load(slot)

        if player is None:
            typewriter_print("That slot is empty.")
            return

        self.player = player

        typewriter_print(f"\nWelcome back, {player.name}!")

        self.look()
    # ========================================================
    # TAKE ITEM
    # ========================================================

    def take(self, item):

        location = LOCATIONS.get(self.player.location)

        if location is None:

            typewriter_print("Location not found.")
            return

        for current_item in location.items:

            if current_item.lower() == item.lower():

                self.player.inventory.add(current_item)

                location.items.remove(current_item)

                typewriter_print(f"You picked up {current_item}.")

                self.update_story()

                return

        typewriter_print("That item isn\'there.")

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

        typewriter_print("That person isn\'there.")

    # ========================================================
    # NPC DIALOGUE - part SPECIFIC
    # ========================================================

    def npc_dialogue(self, npc):

        if npc == "Mr Grey":
            self.mr_grey_dialogue()
        elif npc == "Max":
            self.max_dialogue()
        elif npc == "Mr Patel":
            self.mr_patel_dialogue()
        elif npc == "Mummy":
            self.mum_dialogue()
        elif npc == "Daddy":
            self.dad_dialogue()
        elif npc == "Mr Gordon":
            self.mr_gordon_dialogue()
        else:
            print()
            typewriter_print(f"{npc} smiles.")

    def mr_grey_dialogue(self):
        print()
        if self.part == 1:
            typewriter_print('"Today we are examining the reactivity series."')
            typewriter_print('"Pay close attention to how metals react with different elements."')
            typewriter_print('"I\'ve just heard about a new metal discovered in volcanic eruptions."')
            typewriter_print('"It\'s being called Xonium. Fascinating stuff."')
            self.player.objectives.complete("Attend Science Class")
            self.player.objectives.complete("Listen to the Lesson")
        if self.part == 9:
            typewriter_print('"Wow. That is a very interesting robot. This may just win the competition."')
            typewriter_print('"Wait until part 10 before coming back."')
            typewriter_print('"Then we\'ll decide on the winner."')
            typewriter_print('"That is very fascinating."')
            self.player.objectives.complete("Go to School")
            self.check_objectives_complete

        elif self.part == 14:
            typewriter_print('"You\'re asking about Xonium? That\'s unusual."')
            typewriter_print('"From what I\'ve read, it\'s highly reactive with water."')
            typewriter_print('"If it\'s in batteries... that could be dangerous if they corrode."')
            self.player.objectives.complete("Talk to Mr Grey")
        else:
            typewriter_print('"Is there anything you\'d like to discuss about science?"')

    def max_dialogue(self):
        print()
        if self.part == 2:
            typewriter_print('"Hey! Want to team up for the electronics competition?"')
            typewriter_print('"We could build something amazing together!"')
            typewriter_print('"I\'ve been thinking about a robot. What do you say?"')
            self.player.objectives.complete("Talk to Max")
        elif self.part == 5:
            typewriter_print('"I got one of those new Xonium phones! They\'re incredible!"')
            typewriter_print('"Let\'s design our robot tonight. I have so many ideas."')
            self.player.objectives.complete("Meet Max at Workshop")
        elif self.part == 6:
            typewriter_print('"I think the robot should have wings!"')
            typewriter_print('"Let\'s plan it some more. We need to make blueprints. Remember, your pencil is in your toolkit."')
            self.player.objectives.complete("Design the Robot")
        elif self.part == 11:
            typewriter_print('"I think We should research the phones!"')
            typewriter_print('"Let\'s look at the internet to find out."')
            self.player.objectives.complete("Have a meeting")
        elif self.part == 12:
            typewriter_print('"I saw something suspicious earlier."')
            typewriter_print('"A student met someone in the park and exchanged something."')
            typewriter_print('"I think they were selling those phones. We should investigate."')
            self.player.objectives.complete("Listen to Max\'s Suspicion")
        elif self.part == 20:
            typewriter_print('"Help! I\'m trapped! They found me at the market!"')
            typewriter_print('"Please, you have to get me out of here!"')
            self.player.objectives.complete("Find Max")
        elif self.part == 23:
            typewriter_print('"Use the phone, Zach! It\'s not just a phone!"')
            typewriter_print('"I don\'tknow what it is, but I know it\'s important!"')
            typewriter_print('"Trust it!"')
        else:
            typewriter_print('"Hey, how are you doing?"')

    def mr_patel_dialogue(self):
        print()
        if self.part == 3:
            typewriter_print('"Welcome! Looking for electronics components?"')
            typewriter_print('"These Xonium phones just came in. They\'re selling fast!"')
            typewriter_print('"I have a special discount for you today."')
            self.player.objectives.complete("Meet Mr Patel")
        elif self.part == 18:
            typewriter_print('"Ah, looking for more components?"')
            typewriter_print('"Actually, I need to talk to you about those phones..."')
            typewriter_print('"I don\'tthink I should have sold them. I\'ve had some strange orders."')
        else:
            typewriter_print('"Can I help you find anything?"')
    
    def mr_gordon_dialogue(self):
        if self.part == 10:
            typewriter_print('"' + self.player.name + ', Max, Get comfortable. This may take a while"')
            typewriter_print('"We need you for a very important mission."')
            typewriter_print('You\'re Confused, "We?"')
            typewriter_print('"Yes, we. See, I\'m a part of a secret organisation known as Xonium Coorp."')
            typewriter_print('"We\'ve discovered a high concentration of the metal xonium in this town - and it\'s not someamazing discovery!"')
            typewriter_print('"You see your phones? well, their actually - we believe - a secret weapon. And we have ten days to stop it..."')
            self.player.objectives.complete("Meet Mr Gordon")
            self.check_objectives_complete()
        else:
            typewriter_print('"You\'re doing well. Keep up the good work"')


    def mum_dialogue(self):
        print()
        typewriter_print('"Don\'t stay out too late."')
        if self.part == 4:
            typewriter_print('"Your father and I are proud of how hard you\'re working."')
            typewriter_print('"Keep it up!"')
            self.player.objectives.complete("Talk to Mum")

    def dad_dialogue(self):
        print()
        if self.part == 4:
            typewriter_print('"How\'s the competition project coming along?"')
            typewriter_print('"Remember, it\'s not just about winning. It\'s about learning."')
            self.player.objectives.complete("Talk to Dad")
        if self.part == 7:
            typewriter_print('"So you need some parts for your robot"')
            typewriter_print('"Sure. They\'ll be here by part 8, so you can build the robot."')
            self.player.objectives.complete("Order Parts")
        else:
            typewriter_print('"Have you finished your homework?"')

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
            typewriter_print("You don\'thave that item.")
            return

        item = item.lower()

        # -------------------------
        # PHONE
        # -------------------------

        if item == "phone":
            self.use_phone()
            return

        if item == "Robot":
            typewriter_print("You test out the robot.")
            if self.part == 9:
                typewriter_print("It flies out the window, but with incredible skill it comes back through the door.")
                typewriter_print("The robot is now ready for entry")
                self.player.objectives.complete("Test the Robot")
                test_robot()

        # -------------------------
        # TOOLKIT
        # -------------------------

        if item == "toolkit":
            typewriter_print("You check over your equipment.")
            if self.player.location == "Max\'s Workshop":
                if  self.part == 6:
                    self.player.objectives.complete("Sketch Plans")
                    self.player.inventory.add("Blueprint")
                    self.check_objectives_complete
                    self.start_part_seven()
            return

        # -------------------------
        # ROBOT BUILDING
        # -------------------------

        if self.player.location != "Max\'s Workshop":
            typewriter_print("You need to be in Max\'s Workshop to build the robot.")
            return

        if item == "robot chassis":
            if not self.robot_parts["robot chassis"]:
                self.robot_parts["robot chassis"] = True
                typewriter_print("The robot chassis is assembled.")
                self.update_story()
                return
            typewriter_print("The chassis is already fitted.")
            return

        if item == "servo motor":
            if not self.robot_parts["servo motor"]:
                self.robot_parts["servo motor"] = True
                typewriter_print("Servo motor installed.")
                self.update_story()
                return
            typewriter_print("That has already been installed.")
            return

        if item == "circuit board":
            if not self.robot_parts["circuit board"]:
                self.robot_parts["circuit board"] = True
                typewriter_print("Circuit board installed.")
                self.update_story()
                return
            typewriter_print("Already installed.")
            return

        if item == "battery pack":
            if not self.robot_parts["battery pack"]:
                self.robot_parts["battery pack"] = True
                typewriter_print("Battery pack connected.")
                self.update_story()
                return
            typewriter_print("Already installed.")
            return

        typewriter_print("Nothing happens.")

    def use_phone(self):
        """Phone interactions by part"""
        print()
        if self.part <= 3:
            typewriter_print("Messages")
            typewriter_print("----------------------------")
            typewriter_print("Mum:")
            typewriter_print("Be home before dinner.")
            print()
            typewriter_print("Dad:")
            typewriter_print("Don\'tforget about the competition.")

        elif self.part <= 10:
            typewriter_print("Messages")
            typewriter_print("----------------------------")
            typewriter_print("Mum:")
            typewriter_print("How\'s the robot coming along?")
            print()
            typewriter_print("Max:")
            typewriter_print("Meet me at the workshop tonight!")

        elif self.part <= 15:
            typewriter_print("Messages")
            typewriter_print("----------------------------")
            typewriter_print("Max:")
            typewriter_print("I\'ve found something weird about those phones...")
            print()
            typewriter_print("Unknown:")
            typewriter_print("Stop asking questions.")

        elif self.part <= 22:
            typewriter_print("Messages")
            typewriter_print("----------------------------")
            typewriter_print("Max:")
            typewriter_print("HELP! I\'m in trouble!")
            print()
            typewriter_print("Unknown:")
            typewriter_print("You\'ve gone too far. There\'s no turning back now.")

        elif self.part == 23:
            print()
            typewriter_print("S-WATCH ACTIVATION SEQUENCE")
            typewriter_print("----------------------------")
            typewriter_print("The device vibrates with energy.")
            typewriter_print('"Hello, Zach. I am S-WATCH."')
            typewriter_print('"You have been selected for a special purpose."')
            typewriter_print('"An organization needs your help. The world needs your help."')
            typewriter_print('"Activate me. Together, we will save lives."')
            self.player.objectives.complete("Activate S-WATCH")

        elif self.part == 24:
            print()
            typewriter_print("S-WATCH FINAL MOMENTS")
            typewriter_print("----------------------------")
            typewriter_print('"The wave is building, Zach..."')
            typewriter_print('"I\'m using everything I have..."')
            typewriter_print('"Say hi to Cephalon for me."')
            typewriter_print('"You were a good friend."')
            self.player.objectives.complete("Witness the Final Wave")

    # ========================================================
    # BUILD ROBOT
    # ========================================================

    def build_robot(self):

        if self.player.location != "Max\'s Workshop":
            typewriter_print("You need to be in Max\'s Workshop.")
            return

        missing = []

        for part in self.robot_parts:
            if not self.robot_parts[part]:
                missing.append(part)

        if missing:
            typewriter_print("\nThe robot is still missing:")
            for part in missing:
                typewriter_print(f" - {part.title()}")
            return

        print()
        typewriter_print("You spend several hours tightening screws,")
        typewriter_print("connecting wires and testing circuits.")
        print()
        typewriter_print("The robot suddenly comes to life.")
        print()
        typewriter_print("Its eyes glow blue.")
        print()
        typewriter_print("Max grins.")
        typewriter_print('"It works!"')

        self.player.inventory.add("robot")
        self.player.objectives.complete("Build the Robot")
        self.update_story()

    # ========================================================
    # ROBOT STATUS
    # ========================================================

    def test_robot(self):
        if "robot" in self.inventory:
            if chapter == 9:
                typewriter_print("The robot flies around.")
                self.player.objectives.complete("Test the Robot")
            else:
                typewriter_print("The robot flies around.")
        else:
            typewriter_print("You don't have a robot to test on...")


    def robot_status(self):

        typewriter_print("\nCompetition Robot")
        typewriter_print("-------------------------")

        for part, installed in self.robot_parts.items():
            if installed:
                typewriter_print(f"[✓] {part.title()}")
            else:
                typewriter_print(f"[ ] {part.title()}")

    # ========================================================
    # partS: 2-25
    # ========================================================

    def start_part_one(self):
        self.player.part = 1
        self.part = 1
        self.player.objectives.clear()
        self.player.objectives.add("Attend Science Class", "Go to the Science Classroom.")
        self.player.objectives.add("Listen to the Lesson", "Pay attention to Mr Grey\'s science lesson.")
        
        typewriter_print("\n" + "=" * 60)
        typewriter_print("part 1: THE SCIENCE LESSON")
        typewriter_print("=" * 60)
        print()
        typewriter_print("It\'s a normal Tuesday morning at school.")
        typewriter_print("You head to your science class, curious as always about what Mr Grey will teach today.")
        typewriter_print("You have no idea how this day will change everything.")

    def start_part_two(self):
        self.player.part = 2
        self.part = 2
        self.player.objectives.clear()
        self.player.objectives.add("Meet Max at Playground", "Go to the Playground and find Max.")
        self.player.objectives.add("Talk to Max", "Discuss the electronics competition with Max.")
        
        typewriter_print("\n" + "=" * 60)
        typewriter_print("part 2: THE PARTNERSHIP")
        typewriter_print("=" * 60)
        print()
        typewriter_print("After science class, you hear an exciting announcement.")
        typewriter_print("The National Children\'s Electronics Competition is coming.")
        typewriter_print("You head to the playground, thinking about potential projects.")

    def start_part_two_debug(self):
        self.player.part = 2
        self.part = 2
        self.player.location = "Playground"
        self.player.objectives.clear()
        self.player.objectives.add("Talk to Max", "Discuss the competition with Max.")
        
        typewriter_print("\n" + "=" * 60)
        typewriter_print("DEBUG MODE: part 2 - Almost Complete")
        typewriter_print("=" * 60)
        print()
        typewriter_print("You are at the Playground where Max is waiting.")
        typewriter_print("You just need to talk to Max to complete part 2.")
        print()
        typewriter_print("Hint: Try 'talk max' to complete the part objective.")

    def start_part_three(self):
        self.player.part = 3
        self.part = 3
        self.player.objectives.clear()
        self.player.objectives.add("Visit Electronics Market", "Go to the Electronics Stall with Max.")
        self.player.objectives.add("Meet Mr Patel", "Talk to the shop owner.")
        
        typewriter_print("\n" + "=" * 60)
        typewriter_print("part 3: COMPONENTS")
        typewriter_print("=" * 60)
        print()
        typewriter_print("The next morning, you and Max set out to the electronics market.")
        typewriter_print("Mr Patel\'s stall is packed with components: servo motors, circuit boards, and more.")
        typewriter_print("As you browse, you notice something unusual.")
        typewriter_print("The new phones everyone is talking about use a strange metallic battery.")

    def start_part_four(self):
        self.player.inventory.add("Phone")
        self.player.part = 4
        self.part = 4
        self.player.objectives.clear()
        self.player.objectives.add("Return Home", "Go back to your home.")
        self.player.objectives.add("Talk to Mum", "Chat with your mother.")
        self.player.objectives.add("Talk to Dad", "Chat with your father.")
        
        typewriter_print("\n" + "=" * 60)
        typewriter_print("part 4: THE NEW PHONE")
        typewriter_print("=" * 60)
        print()
        typewriter_print("Mr Patel offers you a heavily discounted new Xonium phone.")
        typewriter_print("It\'s your lucky day, he says. You accept the offer.")
        typewriter_print("With your arms full of components and your new phone,")
        typewriter_print("you head home as the sun begins to set.")

    def start_part_five(self):
        self.player.part = 5
        self.part = 5
        self.player.objectives.clear()
        self.player.objectives.add("Go to Max\'s Workshop", "Head to the workshop.")
        self.player.objectives.add("Meet Max at Workshop", "Talk to Max about design ideas.")
        
        typewriter_print("\n" + "=" * 60)
        typewriter_print("part 5: THE DESIGN")
        typewriter_print("=" * 60)
        print()
        typewriter_print("That evening, Max arrives at your house.")
        typewriter_print("He\'s also bought a new Xonium phone.")
        typewriter_print("Together, you head to his workshop to start designing your competition entry.")

    def start_part_six(self):
        self.player.part = 6
        self.part = 6
        self.player.objectives.clear()
        self.player.objectives.add("Design the Robot", "Finalize the robot design with Max.")
        self.player.objectives.add("Sketch Plans", "Draw detailed blueprints.")
        
        typewriter_print("\n" + "=" * 60)
        typewriter_print("part 6: CONSTRUCTION BEGINS")
        typewriter_print("=" * 60)
        print()
        typewriter_print("Days pass in a blur of work and planning.")
        typewriter_print("You and Max have designed something special:")
        typewriter_print("A four-wheeled robot with articulated arms and precision servos.")

    def start_part_seven(self):
        self.player.part = 7
        self.part = 7
        self.player.objectives.clear()
        self.player.objectives.add("Buy parts from Mr Patel", "Find the servo motor.")
        self.player.objectives.add("Order Parts", "take your blueprint to dad so he can order your parts.")
        
        typewriter_print("\n" + "=" * 60)
        typewriter_print("part 7: THE HUNT FOR PARTS")
        typewriter_print("=" * 60)
        print()
        typewriter_print("Multiple trips to Mr Patel\'s stall yield most of what you need.")
        typewriter_print("However, finding the right servo motor proves difficult.")

    def start_part_eight(self):
        self.player.part = 8
        self.part = 8
        self.player.objectives.clear()
        self.player.objectives.add("Build the Robot", "Assemble all components.")
        
        typewriter_print("\n" + "=" * 60)
        typewriter_print("part 8: ASSEMBLY")
        typewriter_print("=" * 60)
        print()
        typewriter_print("In the morning, your robot parts turn up.")
        self.player.inventory.add("Robot Chassis")
        self.player.inventory.add("Circuit Board")
        self.player.inventory.add("Battery Pack")
        typewriter_print("Now you need to assemble them at Max's workshop.")

    def start_part_nine(self):
        self.player.inventory.add("Robot")
        self.player.part = 9
        self.part = 9
        self.player.objectives.clear()
        
        typewriter_print("\n" + "=" * 60)
        typewriter_print("part 9: COMPLETION")
        typewriter_print("=" * 60)
        print()
        self.player.objectives.add("Go to School", "Submit your entry.")

    def start_part_ten(self):
        self.player.part = 10
        self.part = 10
        self.player.objectives.clear()
        self.player.objectives.add("Meet Mr Gordon", "See what Mr Gordon has to say.")
        typewriter_print("The day of the National Children\'s Electronics Competition arrives.")
        typewriter_print("Schools from across the region have brought their entries.")
        typewriter_print("You give Mr Grey the Robot, and he puts it on the shelf along with dozens of other entries.")
        sleep(1)
        typewriter_print("\n" + "=" * 60)
        typewriter_print("part 10: COMPETITION DAY")
        typewriter_print("=" * 60)
        print()
        sleep(1)
        typewriter_print("Its eyes glow blue. Its servos move smoothly.")
        typewriter_print("Mr Gordon, the headteacher, watches your robot with great interest")
        typewriter_print("After the competition, when all the kids are gone, he walks up to you...")
        typewriter_print("\"Come to the Science classroom tonight,\" He says, and leaves")

    def start_part_eleven(self):
        self.unlock_inspect()
        self.player.part = 11
        self.part = 11
        self.player.objectives.clear()
        self.player.objectives.add("Have a meeting", "Go to Max's house and have a meeting.")
        self.player.objectives.add("Inspect science classroom", "Look for clues.")
        
        typewriter_print("\n" + "=" * 60)
        typewriter_print("part 11: VICTORY")
        typewriter_print("=" * 60)
        print()
        typewriter_print("You and Max have won!")
        typewriter_print("Your robot outperformed every other entry in the competition.")

    def start_part_twelve(self):
        self.player.part = 12
        self.part = 12
        self.player.objectives.clear()
        self.player.objectives.add("Listen to Max\'s Suspicion", "Let Max tell you what he saw.")
        self.player.objectives.add("Investigate", "Look for clues about the suspicious meeting.")
        
        typewriter_print("\n" + "=" * 60)
        typewriter_print("part 12: SUSPICION")
        typewriter_print("=" * 60)
        print()
        typewriter_print("After the competition, Max pulls you aside.")
        typewriter_print("He noticed something strange earlier: a student from another school")
        typewriter_print("meeting someone in secret during the break.")

    def start_part_thirteen(self):
        self.player.part = 13
        self.part = 13
        self.player.objectives.clear()
        self.player.objectives.add("Research Xonium Phones", "Find information about the new phones.")
        self.player.objectives.add("Visit Town Centre", "Look around the town.")
        
        typewriter_print("\n" + "=" * 60)
        typewriter_print("part 13: STRANGE DISCOVERY")
        typewriter_print("=" * 60)
        print()
        typewriter_print("Following your leads, you discover something unsettling.")
        typewriter_print("The Xonium phones are spreading rapidly through the city.")

    def start_part_fourteen(self):
        self.player.part = 14
        self.part = 14
        self.player.objectives.clear()
        self.player.objectives.add("Go to School", "Head to the Science Classroom.")
        self.player.objectives.add("Talk to Mr Grey", "Ask him about Xonium.")
        
        typewriter_print("\n" + "=" * 60)
        typewriter_print("part 14: SEEKING ANSWERS")
        typewriter_print("=" * 60)
        print()
        typewriter_print("You remember what Mr Grey taught you about reactive metals.")
        typewriter_print("You decide to ask him about Xonium directly.")

    def start_part_fifteen(self):
        self.player.part = 15
        self.part = 15
        self.player.objectives.clear()
        self.player.objectives.add("Go to Library", "Head to the Library.")
        self.player.objectives.add("Research Xonium", "Find information in scientific journals.")
        
        typewriter_print("\n" + "=" * 60)
        typewriter_print("part 15: RESEARCH")
        typewriter_print("=" * 60)
        print()
        typewriter_print("Mr Grey\'s warnings send you to the library immediately.")
        typewriter_print("You dig through scientific journals and recent articles.")
        typewriter_print("What you find is shocking: Xonium reacts violently with water.")

    def start_part_sixteen(self):
        self.player.part = 16
        self.part = 16
        self.player.objectives.clear()
        self.player.objectives.add("Return Home", "Go back to your house.")
        self.player.objectives.add("Wait for Max", "Max will arrive with important news.")
        
        typewriter_print("\n" + "=" * 60)
        typewriter_print("part 16: THE TRUTH EMERGES")
        typewriter_print("=" * 60)
        print()
        typewriter_print("Your blood runs cold as the implications sink in.")
        typewriter_print("Thousands of people are carrying time bombs in their pockets.")

    def start_part_seventeen(self):
        self.player.part = 17
        self.part = 17
        self.player.objectives.clear()
        self.player.objectives.add("Meet Max", "Discuss Max\'s findings.")
        self.player.objectives.add("Track Phone Sales", "Find where the phones are coming from.")
        
        typewriter_print("\n" + "=" * 60)
        typewriter_print("part 17: THE HUNT BEGINS")
        typewriter_print("=" * 60)
        print()
        typewriter_print("Max arrives with his own news: he\'s been tracking the phone sales.")
        typewriter_print("The distribution seems deliberate. Organized.")

    def start_part_eighteen(self):
        self.player.part = 18
        self.part = 18
        self.player.objectives.clear()
        self.player.objectives.add("Go to Electronics Stall", "Return to the market.")
        self.player.objectives.add("Question Mr Patel", "Talk to the shop owner.")
        
        typewriter_print("\n" + "=" * 60)
        typewriter_print("part 18: CONFRONTATION")
        typewriter_print("=" * 60)
        print()
        typewriter_print("Your investigation leads back to Mr Patel\'s stall.")
        typewriter_print("How did a small electronics vendor get access to so many Xonium phones?")

    def start_part_nineteen(self):
        self.player.part = 19
        self.part = 19
        self.player.objectives.clear()
        self.player.objectives.add("Go to Police Station", "Head to the station.")
        self.player.objectives.add("Report Findings", "Tell the police what you\'ve discovered.")
        
        typewriter_print("\n" + "=" * 60)
        typewriter_print("part 19: PROOF")
        typewriter_print("=" * 60)
        print()
        typewriter_print("You\'ve gathered enough evidence.")
        typewriter_print("The police need to know about the dangerous phones.")

    def start_part_twenty(self):
        self.player.part = 20
        self.part = 20
        self.player.objectives.clear()
        self.player.objectives.add("Check Your Phone", "Use your phone to track Max.")
        self.player.objectives.add("Find Max", "Max has disappeared. Track him down.")
        
        typewriter_print("\n" + "=" * 60)
        typewriter_print("part 20: MAX DISAPPEARS")
        typewriter_print("=" * 60)
        print()
        typewriter_print("After speaking with the police, you notice Max hasn\'tanswered your calls.")
        typewriter_print("This isn\'tlike him. Your stomach drops.")

    def start_part_twentyone(self):
        self.player.part = 21
        self.part = 21
        self.player.objectives.clear()
        self.player.objectives.add("Use Phone GPS", "Use your phone to locate the source.")
        self.player.objectives.add("Search the Building", "Find the office building.")
        
        typewriter_print("\n" + "=" * 60)
        typewriter_print("part 21: THE CHASE")
        typewriter_print("=" * 60)
        print()
        typewriter_print("Your phone suddenly vibrates with a message: a location.")
        typewriter_print("The largest concentration of Xonium phones is coming from an office building.")

    def start_part_twentytwo(self):
        self.player.part = 22
        self.part = 22
        self.player.objectives.clear()
        self.player.objectives.add("Enter the Building", "Go inside and confront them.")
        self.player.objectives.add("Survive Capture", "Avoid being trapped.")
        
        typewriter_print("\n" + "=" * 60)
        typewriter_print("part 22: CAPTURED")
        typewriter_print("=" * 60)
        print()
        typewriter_print("The building is a trap. You\'re captured immediately.")
        typewriter_print("But you didn\'tcome empty-handed. Your new Xonium phone is in your pocket.")

    def start_part_twentythree(self):
        self.player.part = 23
        self.part = 23
        self.player.objectives.clear()
        self.player.objectives.add("Find Max", "Locate your friend.")
        self.player.objectives.add("Activate S-WATCH", "Use your phone\'s hidden power.")
        
        typewriter_print("\n" + "=" * 60)
        typewriter_print("part 23: THE S-WATCH AWAKENS")
        typewriter_print("=" * 60)
        print()
        typewriter_print("As they question you, Max suddenly appears.")
        typewriter_print("He\'s alive, but trapped with you.")
        typewriter_print('"Use the phone!" he shouts. "It\'s not just a phone!"')

    def start_part_twentyfour(self):
        self.player.part = 24
        self.part = 24
        self.player.objectives.clear()
        self.player.objectives.add("Release the Wave", "Let the S-WATCH do what it was meant to do.")
        self.player.objectives.add("Witness the Final Wave", "See the energy pulse.")
        
        typewriter_print("\n" + "=" * 60)
        typewriter_print("part 24: THE WAVE")
        typewriter_print("=" * 60)
        print()
        typewriter_print("You activate the device.")
        typewriter_print("A massive wave of energy explodes outward.")
        typewriter_print("Every Xonium phone in the city goes dark simultaneously.")

    def start_part_twentyfive(self):
        self.player.part = 25
        self.part = 25
        self.player.objectives.clear()
        self.player.objectives.add("Escape the Building", "Get to safety.")
        self.player.objectives.add("Meet the Mysterious Figure", "Find out who is offering help.")
        self.player.objectives.add("Board the Ship", "Accept the offer and escape Earth.")
        
        typewriter_print("\n" + "=" * 60)
        typewriter_print("part 25: DEPARTURE")
        typewriter_print("=" * 60)
        print()
        typewriter_print("The town erupts into chaos.")
        typewriter_print("But in the confusion, you and Max escape.")
        typewriter_print("A figure emerges from the darkness, offering safe passage.")

    def book_one_complete(self):
        typewriter_print("\n" + "=" * 60)
        typewriter_print("THE S-WATCH - COMPLETE")
        typewriter_print("=" * 60)
        print()
        typewriter_print("You board the ship called Cephalon.")
        typewriter_print("As it rises above Earth, you watch your homeworld shrink below.")
        typewriter_print("A clone remains behind to take your place.")
        print()
        typewriter_print("Mr Gordon, the supposed villain, is banished as blame falls on him.")
        typewriter_print("But you know the truth is far more complicated.")
        print()
        typewriter_print("Your S-WATCH has sacrificed itself to save you and Max.")
        typewriter_print("But its final words echo in your mind: 'Say hi to Cephalon for me.'")
        print()
        typewriter_print("You board a massive ship unlike anything you\'ve ever seen.")
        typewriter_print("This is just the beginning.")
        print()
        typewriter_print("=" * 60)
        typewriter_print("Book 1: The S-WATCH")
        typewriter_print("COMPLETED")
        typewriter_print("=" * 60)
        print()
        typewriter_print("Thank you for playing.")
        typewriter_print("Book 2: Mission Citrus will be available soon.")
        print()
        self.running = False

    # ========================================================
    # GAME STATUS
    # ========================================================

    def status(self):
        typewriter_print("\n" + "=" * 60)
        typewriter_print("PLAYER STATUS")
        typewriter_print("=" * 60)
        typewriter_print(f"Book: {self.player.book}")
        typewriter_print(f"part: {self.part}")
        typewriter_print(f"Location: {self.player.location}")
        typewriter_print(f"Health: {self.player.health}")
        typewriter_print(f"Lives: {self.player.lives}")

    # ========================================================
    # WHERE
    # ========================================================

    def where(self):
        print()
        typewriter_print("Current Location")
        typewriter_print("----------------")
        typewriter_print(self.player.location)

    # ========================================================
    # DEBUG
    # ========================================================

    def debug(self):
        print()
        typewriter_print("DEBUG INFORMATION")
        typewriter_print("------------------------")
        typewriter_print("Book:", self.player.book)
        typewriter_print("part:", self.part)
        typewriter_print("Location:", self.player.location)
        typewriter_print("Robot Parts")
        for part, value in self.robot_parts.items():
            typewriter_print(f"{part:15} {value}")

    # ========================================================
    # QUIT
    # ========================================================

    def quit(self):
        print()
        answer = input("Save before quitting? (y/n): ").lower()
        if answer == "y":
            self.save()
        print()
        typewriter_print("Logging out of The Xonium Chronicles . . . updating data . . . Logging out . . .")
        sleep(3)
        typewriter_print("Program successfully terminated")
        self.running = False
