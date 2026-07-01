import engine

from player import Player
from engine import GameEngine


def main():

    print("Welcome to The Xonium Chronicles!")

    name = input("Enter your name: ")

    if name.strip() == "":
        name = "Zach"

    player = Player(name)

    game = GameEngine(player)

    game.start()


if __name__ == "__main__":
    main()

GameEngine.start_chapter_one()