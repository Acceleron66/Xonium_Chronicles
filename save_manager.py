import os
import pickle

SAVE_FOLDER = "saves"

if not os.path.exists(SAVE_FOLDER):
    os.makedirs(SAVE_FOLDER)


class SaveManager:

    def __init__(self):
        self.slots = 3

    # -------------------------
    # Save
    # -------------------------

    def save(self, player, slot):

        filename = os.path.join(
            SAVE_FOLDER,
            f"slot{slot}.sav"
        )

        with open(filename, "wb") as file:

            pickle.dump(player, file)

        print("Game saved.")

    # -------------------------
    # Load
    # -------------------------

    def load(self, slot):

        filename = os.path.join(
            SAVE_FOLDER,
            f"slot{slot}.sav"
        )

        if not os.path.exists(filename):

            return None

        with open(filename, "rb") as file:

            return pickle.load(file)

    # -------------------------
    # Display Slots
    # -------------------------

    def show_slots(self):

        print()

        for slot in range(1, self.slots + 1):

            filename = os.path.join(
                SAVE_FOLDER,
                f"slot{slot}.sav"
            )

            if not os.path.exists(filename):

                print(f"{slot}. Empty")

                continue

            with open(filename, "rb") as file:

                player = pickle.load(file)

            print(
                f"{slot}. "
                f"{player.name}  "
                f"Book {player.book}  "
                f"Chapter {player.chapter}"
            )