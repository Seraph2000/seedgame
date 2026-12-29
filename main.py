from parser import parse
from player import Player
from world import build_world

HELP = """Commands:
  look           describe the room
  go <direction> move, e.g. go north
  who am i       remember yourself
  help           show this list
  quit           stop playing"""


class Game:
    def __init__(self, name):
        self.player = Player(name, build_world())
        self.running = True

    def handle(self, command):
        """Carry out one command and return the text to show."""
        verb, rest = parse(command)

        if verb == "":
            return "Say something. Try 'help'."
        elif verb == "look":
            return self.player.room.describe()
        elif verb == "go":
            return self.go(rest)
        elif (verb, rest) == ("who", "am i"):
            return self.player.describe()
        elif verb == "help":
            return HELP
        elif verb == "quit":
            self.running = False
            return "You close your eyes."
        else:
            return f"You try to '{command.strip()}'. Nothing happens."

    def go(self, direction):
        if direction == "":
            return "Go where? Try 'go north'."
        if self.player.go(direction):
            return self.player.room.describe()
        return f"There is no exit to the {direction}."


def main():
    print("You wake up in a dark room.")
    print("You can't remember how you got there.")

    try:
        name = input("What is your name? ").strip() or "Nobody"
        game = Game(name)
        print("Type 'help' to see what you can do.")

        while game.running:
            print("\n" + game.handle(input("\n> ")))
    except (EOFError, KeyboardInterrupt):
        print("\nYou close your eyes.")


if __name__ == "__main__":
    main()
