"""
The Xonium Chronicles
inventory.py

Handles the player's inventory.
"""


class Inventory:

    def __init__(self):

        self.items = []

    # ==========================================
    # Add an Item
    # ==========================================

    def add(self, item):

        if item not in self.items:

            self.items.append(item)
            print(f"\nAdded '{item}' to your inventory.")

        else:

            print(f"\nYou already have '{item}'.")

    # ==========================================
    # Remove an Item
    # ==========================================

    def remove(self, item):

        if item in self.items:

            self.items.remove(item)
            print(f"\nRemoved '{item}'.")

        else:

            print(f"\nYou don't have '{item}'.")

    # ==========================================
    # Check for an Item
    # ==========================================

    def has(self, item):

        return item in self.items

    # ==========================================
    # Display Inventory
    # ==========================================

    def show(self):

        print("\n========== INVENTORY ==========\n")

        if len(self.items) == 0:

            print("Your inventory is empty.")

            return

        for number, item in enumerate(self.items, start=1):

            print(f"{number}. {item}")

    # ==========================================
    # Empty Inventory
    # ==========================================

    def clear(self):

        self.items.clear()

    # ==========================================
    # Count Items
    # ==========================================

    def count(self):

        return len(self.items)

def has(self, item):

    item = item.lower()

    for inventory_item in self.items:

        if inventory_item.lower() == item:
            return True

    return False