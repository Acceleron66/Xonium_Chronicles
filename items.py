"""
The Xonium Chronicles
items.py

Stores every item that can appear in the game.
"""


# ======================================================
# Item Class
# ======================================================

class Item:

    def __init__(self, name, description, value=0, item_type="Misc"):

        self.name = name
        self.description = description
        self.value = value
        self.item_type = item_type

    def inspect(self):

        print("\n" + "=" * 40)
        print(self.name)
        print("=" * 40)
        print(self.description)
        print(f"\nType : {self.item_type}")
        print(f"Value: £{self.value}")
        print("=" * 40)


# ======================================================
# Item Database
# ======================================================

class ItemDatabase:

    def __init__(self):

        self.items = {

            # --------------------------
            # Story Items
            # --------------------------

            "Phone": Item(
                "Phone",
                "Your mobile phone. Your parents use it to track your location.",
                300,
                "Story"
            ),

            "Competition Leaflet": Item(
                "Competition Leaflet",
                "Information about the National Children's Electronics Competition.",
                0,
                "Story"
            ),

            "S-WATCH": Item(
                "S-WATCH",
                "A mysterious watch capable of incredible things.",
                0,
                "Story"
            ),

            "Agency Pass": Item(
                "Agency Pass",
                "Allows entry into secure Agency buildings.",
                0,
                "Story"
            ),

            # --------------------------
            # Electronics
            # --------------------------

            "Toolkit": Item(
                "Toolkit",
                "Contains screwdrivers, pliers and useful tools.",
                45,
                "Tool"
            ),

            "Circuit Board": Item(
                "Circuit Board",
                "A programmable circuit board.",
                18,
                "Robot Part"
            ),

            "Servo Motor": Item(
                "Servo Motor",
                "Allows a robot to move accurately.",
                20,
                "Robot Part"
            ),

            "Ultrasonic Sensor": Item(
                "Ultrasonic Sensor",
                "Measures distance using sound.",
                16,
                "Robot Part"
            ),

            "Camera Module": Item(
                "Camera Module",
                "A tiny digital camera.",
                22,
                "Robot Part"
            ),

            "Battery Pack": Item(
                "Battery Pack",
                "Powers electronic projects.",
                14,
                "Robot Part"
            ),

            "LED Kit": Item(
                "LED Kit",
                "A collection of coloured LEDs.",
                6,
                "Robot Part"
            ),

            # --------------------------
            # Healing
            # --------------------------

            "First Aid Kit": Item(
                "First Aid Kit",
                "Restores some health.",
                35,
                "Medical"
            ),

            "Energy Drink": Item(
                "Energy Drink",
                "Restores a little health.",
                5,
                "Medical"
            ),

            # --------------------------
            # Future Items
            # --------------------------

            "Xonium Sample": Item(
                "Xonium Sample",
                "A tiny piece of the mysterious new metal.",
                500,
                "Scientific"
            ),

            "Cephalon Key": Item(
                "Cephalon Key",
                "Grants access to the Cephalon.",
                0,
                "Story"
            )

        }

    # ==================================================

    def get(self, name):

        return self.items.get(name)

    # ==================================================

    def exists(self, name):

        return name in self.items

    # ==================================================

    def show_all(self):

        print("\n========== ITEMS ==========\n")

        for item in sorted(self.items):

            print(item)

    # ==================================================

    def show_category(self, category):

        print(f"\n========== {category.upper()} ==========\n")

        found = False

        for item in self.items.values():

            if item.item_type.lower() == category.lower():

                print(item.name)
                found = True

        if not found:

            print("No items found.")

    # ==================================================

    def inspect(self, name):

        item = self.get(name)

        if item:

            item.inspect()

        else:

            print("Unknown item.")


# ======================================================
# Global Database
# ======================================================

ITEMS = ItemDatabase()


# ======================================================
# Test
# ======================================================

if __name__ == "__main__":

    ITEMS.show_all()

    print()

    ITEMS.inspect("Toolkit")