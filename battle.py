"""
The Xonium Chronicles
battle.py

A simple turn-based battle system.
"""

import random


class Enemy:
    """Represents an enemy."""

    def __init__(self, name, health, attack):
        self.name = name
        self.health = health
        self.max_health = health
        self.attack = attack

    def is_alive(self):
        return self.health > 0


class Battle:

    def __init__(self, player, enemy):
        self.player = player
        self.enemy = enemy

    # ----------------------------
    # Display Status
    # ----------------------------

    def display(self):

        print("\n" + "=" * 50)
        print("BATTLE")
        print("=" * 50)

        print(f"\n{self.player.name}")
        print(f"Health: {self.player.health}/{self.player.max_health}")

        print()

        print(self.enemy.name)
        print(f"Health: {self.enemy.health}/{self.enemy.max_health}")

        print("=" * 50)

    # ----------------------------
    # Player Turn
    # ----------------------------

    def player_turn(self):

        while True:

            print("\nChoose an action:")

            print("1. Attack")
            print("2. Heal")
            print("3. Run")

            choice = input("> ")

            if choice == "1":

                damage = random.randint(8, 15)

                self.enemy.health -= damage

                print(f"\nYou hit {self.enemy.name} for {damage} damage!")

                return

            elif choice == "2":

                heal = random.randint(10, 20)

                self.player.heal(heal)

                print(f"\nYou healed {heal} health.")

                return

            elif choice == "3":

                if random.randint(1, 100) <= 50:

                    print("\nYou escaped!")

                    return "run"

                else:

                    print("\nYou couldn't escape!")

                    return

            else:

                print("Invalid choice.")

    # ----------------------------
    # Enemy Turn
    # ----------------------------

    def enemy_turn(self):

        if not self.enemy.is_alive():
            return

        damage = random.randint(
            self.enemy.attack - 2,
            self.enemy.attack + 2
        )

        if damage < 1:
            damage = 1

        print(f"\n{self.enemy.name} attacks!")

        self.player.take_damage(damage)

        print(f"You take {damage} damage.")

    # ----------------------------
    # Main Battle Loop
    # ----------------------------

    def start(self):

        print(f"\nA wild {self.enemy.name} appears!")

        while True:

            self.display()

            result = self.player_turn()

            if result == "run":
                return False

            if not self.enemy.is_alive():

                print(f"\nYou defeated {self.enemy.name}!")

                reward = random.randint(10, 30)

                self.player.earn_money(reward)

                print(f"You found £{reward}.")

                return True

            self.enemy_turn()

            if self.player.health <= 0:

                if self.player.lives <= 0:

                    print("\nYou have been defeated.")

                    return False

                print("\nYou lost a life!")

                return False


# -------------------------------------------------
# Test Battle
# -------------------------------------------------

if __name__ == "__main__":

    class TestPlayer:

        def __init__(self):

            self.name = "Zach"

            self.health = 100
            self.max_health = 100

            self.lives = 3

            self.money = 0

        def heal(self, amount):

            self.health += amount

            if self.health > self.max_health:

                self.health = self.max_health

        def take_damage(self, amount):

            self.health -= amount

            if self.health <= 0:

                self.lives -= 1

                if self.lives > 0:

                    self.health = self.max_health

        def earn_money(self, amount):

            self.money += amount


    player = TestPlayer()

    enemy = Enemy("Security Drone", 40, 10)

    battle = Battle(player, enemy)

    battle.start()

    print("\nBattle finished.")