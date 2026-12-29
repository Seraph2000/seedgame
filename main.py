import sys
from pathlib import Path

from mentor import BIG_O_HELP, Mentor
from parser import parse
from player import Player
from progress import Progress
from world import build_world

HERE = Path(__file__).parent

HELP = """Commands:
  look           describe the room
  go <direction> move, e.g. go north
  who am i       remember yourself
  talk           ask the mentor for the list of challenges
  try <name>     start a challenge, and the clock
  boss           fight the Stage 1 boss
  check          check your answer
  big o          a plain guide to Big O
  give up        stop the current attempt
  help           show this list
  quit           stop playing"""


class Game:
    def __init__(self, name, mentor):
        self.player = Player(name, build_world())
        self.mentor = mentor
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
        elif verb in ("talk", "try", "boss"):
            return self.ask_mentor(verb, rest)
        elif verb == "check":
            return self.mentor.check()
        elif (verb, rest) == ("give", "up"):
            return self.mentor.give_up()
        elif (verb, rest) == ("big", "o"):
            return BIG_O_HELP
        elif verb == "answer":
            return self.mentor.answer(rest)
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

    def ask_mentor(self, verb, rest):
        if not self.player.room.has_mentor:
            return "Your voice echoes. The mentor isn't here."
        if verb == "try":
            return self.mentor.start(rest)
        if verb == "boss":
            return self.mentor.fight()
        return self.mentor.talk()


def main():
    # Some Windows terminals can't show symbols like √: print "?" instead of crashing.
    sys.stdout.reconfigure(errors="replace")

    print("You wake up in a dark room.")
    print("You can't remember how you got there.")

    try:
        progress = Progress(HERE / "save.json")
        if progress.name:
            print(f"Welcome back, {progress.name}.")
        else:
            progress.name = input("What is your name? ").strip() or "Nobody"
            progress.save()
        game = Game(progress.name, Mentor(progress, HERE / "answers"))
        print("Type 'help' to see what you can do.")

        while game.running:
            print("\n" + game.handle(input("\n> ")))
    except (EOFError, KeyboardInterrupt):
        print("\nYou close your eyes.")


if __name__ == "__main__":
    main()
