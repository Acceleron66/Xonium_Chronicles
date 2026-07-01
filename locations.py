"""
The Xonium Chronicles
locations.py

Simple location system.
"""


# ==================================================
# Location Class
# ==================================================

class Location:

    def __init__(self, name, description):

        self.name = name
        self.description = description

        self.exits = []
        self.characters = []
        self.items = []

    # ----------------------------------------------

    def add_exit(self, location):

        if location not in self.exits:

            self.exits.append(location)

    # ----------------------------------------------

    def add_character(self, character):

        self.characters.append(character)

    # ----------------------------------------------

    def add_item(self, item):

        self.items.append(item)

    # ----------------------------------------------

    def show(self):

        print("\n" + "=" * 50)
        print(self.name.upper())
        print("=" * 50)

        print(self.description)

        if self.characters:

            print("\nPeople:")

            for person in self.characters:

                print(f" - {person}")

        if self.items:

            print("\nItems:")

            for item in self.items:

                print(f" - {item}")

        if self.exits:

            print("\nExits:")

            for exit in self.exits:

                print(f" - {exit}")

        print()


# ==================================================
# Location Manager
# ==================================================

class LocationManager:

    def __init__(self):

        self.locations = {}

        self.create_locations()

    # ----------------------------------------------

    def add(self, location):

        self.locations[location.name.lower()] = location

    # ----------------------------------------------

    def get(self, name):

        return self.locations.get(name.lower())

    # ----------------------------------------------

    def exists(self, name):

        return name.lower() in self.locations

    # ----------------------------------------------

    def show(self, name):

        location = self.get(name)

        if location:

            location.show()

        else:

            print("Unknown location.")

    # ----------------------------------------------

    def create_locations(self):
                # ===========================
        # Zach's Workshop
        # ===========================

        workshop = Location(

            "Workshop",

            "A spare room converted into Zach's workshop. Shelves are lined with electronic parts, tools and half-finished projects. A workbench stands beneath the window."

        )

        workshop.add_item("Screwdriver")
        workshop.add_item("Circuit Board")
        workshop.add_item("Robot Chassis")

        workshop.add_exit("Home")

        # ===========================
        # Electronics Stall
        # ===========================

        electronics = Location(

            "Electronics Stall",

            "Mr Patel's stall is packed with electronic components. Small drawers stretch from floor to ceiling, each carefully labelled."

        )

        electronics.add_character("Mr Patel")

        electronics.add_item("Servo Motor")
        electronics.add_item("Sensor")
        electronics.add_item("Battery Pack")
        electronics.add_item("Phone")

        electronics.add_exit("Marketplace")

        # ===========================
        # Max's Workshop
        # ===========================

        max_workshop = Location(

            "Max's Workshop",

            "Max's workshop is larger than yours. A nearly completed competition robot sits proudly on a workbench."

        )

        max_workshop.add_character("Max")

        max_workshop.add_item("Robot Arm")

        max_workshop.add_exit("Max's House")

        # ===========================
        # School Corridor
        # ===========================

        corridor = Location(

            "School Corridor",

            "Students rush between classrooms while teachers remind everyone not to run."

        )

        corridor.add_exit("Science Classroom")
        corridor.add_exit("School")

        # ===========================
        # Register New Locations
        # ===========================

        self.add(workshop)
        self.add(electronics)
        self.add(max_workshop)
        self.add(corridor)

        # ===========================
        # School
        # ===========================

        school = Location(

            "School",

            "A busy secondary school. Students hurry between lessons."

        )

        school.add_exit("Science Classroom")
        school.add_exit("School Corridor")
        school.add_exit("Playground")
        school.add_exit("Town Centre")

        # ===========================
        # Science Classroom
        # ===========================

        science = Location(

            "Science Classroom",

            "Mr Grey's classroom. Shelves are filled with chemicals and experiments."

        )

        science.add_character("Mr Grey")

        science.add_exit("School")

        # ===========================
        # Playground
        # ===========================

        playground = Location(

            "Playground",

            "Students gather here during break."

        )

        playground.add_character("Max")

        playground.add_exit("School")

        # ===========================
        # Town Centre
        # ===========================

        town = Location(

            "Town Centre",

            "The centre of town. Roads lead in every direction."

        )

        town.add_exit("School")
        town.add_exit("Marketplace")
        town.add_exit("Park")
        town.add_exit("Home")
        town.add_exit("Max's House")

        # ===========================
        # Marketplace
        # ===========================

        market = Location(

            "Marketplace",

            "Rows of stalls sell electronics, food and everyday items."

        )

        market.add_character("Mr Patel")

        market.add_item("Battery Pack")
        market.add_item("Servo Motor")

        market.add_exit("Town Centre")
        market.add_exit("Electronics Stall")

        # ===========================
        # Park
        # ===========================

        park = Location(

            "Park",

            "A quiet park with trees, benches and a small pond."

        )

        park.add_exit("Town Centre")

        # ===========================
        # Home
        # ===========================

        home = Location(

            "Home",

            "Your family home. Your workshop is upstairs."

        )

        home.add_item("Toolkit")

        home.add_exit("Workshop")
        home.add_exit("Town Centre")

        # ===========================
        # Max's House
        # ===========================

        max_house = Location(

            "Max's House",

            "A tidy house with an impressive workshop full of electronics."

        )

        max_house.add_character("Max")

        max_house.add_exit("Town Centre")
        max_house.add_exit("Max's Workshop")

        

        # ===========================
        # Register Locations
        # ===========================

        self.add(school)
        self.add(science)
        self.add(playground)
        self.add(town)
        self.add(market)
        self.add(park)
        self.add(home)
        self.add(max_house)


# ==================================================
# Global Location Manager
# ==================================================

LOCATIONS = LocationManager()


# ==================================================
# Test
# ==================================================

if __name__ == "__main__":

    current = LOCATIONS.get("School")

    while True:

        current.show()

        command = input("> ").lower().strip()

        if command == "quit":

            break

        if command.startswith("go "):

            destination = command[3:].strip()

            if destination in [x.lower() for x in current.exits]:

                current = LOCATIONS.get(destination)

            else:

                print("You can't go there.")

        else:

            print("Commands:")
            print("go <location>")
            print("quit")