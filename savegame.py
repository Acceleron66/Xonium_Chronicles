"""
The Xonium Chronicles
savegame.py

Handles saving and loading games.
"""

import json
import os

from player import Player


SAVE_FOLDER = "saves"


# ==================================================
# Create Save Folder
# ==================================================

def create_save_folder():

    if not os.path.exists(SAVE_FOLDER):

        os.makedirs(SAVE_FOLDER)


# ==================================================
# Save Path
# ==================================================

def save_path(slot):

    return os.path.join(SAVE_FOLDER, f"save{slot}.json")


# ==================================================
# Save Exists
# ==================================================

def save_exists(slot=1):

    create_save_folder()

    return os.path.exists(save_path(slot))


# ==================================================
# Save Game
# ==================================================

def save_game(player, slot=1):

    create_save_folder()

    filename = save_path(slot)

    with open(filename, "w") as file:

        json.dump(player.to_dict(), file, indent=4)

    print(f"\nGame saved to Slot {slot}.")


# ==================================================
# Load Game
# ==================================================

def load_game(slot=1):

    filename = save_path(slot)

    if not os.path.exists(filename):

        print("\nNo save exists.")

        return None

    with open(filename, "r") as file:

        data = json.load(file)

    return Player.from_dict(data)


# ==================================================
# Delete Save
# ==================================================

def delete_save(slot):

    filename = save_path(slot)

    if os.path.exists(filename):

        os.remove(filename)

        print(f"\nDeleted save slot {slot}.")

    else:

        print("\nNo save exists.")


# ==================================================
# Autosave
# ==================================================

def autosave(player):

    save_game(player, 0)


# ==================================================
# Load Autosave
# ==================================================

def load_autosave():

    if save_exists(0):

        return load_game(0)

    return None


# ==================================================
# Save Menu
# ==================================================

def save_menu(player):

    print("\n========== SAVE GAME ==========\n")

    print("1. Slot 1")
    print("2. Slot 2")
    print("3. Slot 3")
    print()

    choice = input("> ")

    if choice in ("1", "2", "3"):

        save_game(player, int(choice))

    else:

        print("Invalid slot.")


# ==================================================
# Load Menu
# ==================================================

def load_menu():

    print("\n========== LOAD GAME ==========\n")

    print("1. Slot 1")
    print("2. Slot 2")
    print("3. Slot 3")
    print()

    choice = input("> ")

    if choice in ("1", "2", "3"):

        return load_game(int(choice))

    print("Invalid slot.")

    return None


# ==================================================
# List Saves
# ==================================================

def list_saves():

    create_save_folder()

    print("\n========== SAVES ==========\n")

    for slot in range(1, 4):

        if save_exists(slot):

            print(f"Slot {slot}  ✓")

        else:

            print(f"Slot {slot}  Empty")

    print()