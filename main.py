from player import Player
from world import build_world

def main():
    print("You wake up in a dark room")
    print("You can't remember how you got there.")

    current_room = build_world()
    player = Player("Seraphina")

    while True:
        command = input("> ").strip().lower()

        if command == "look":
            current_room.describe()
        elif command == "who am i":
            player.describe()
        elif command.startswith("go "):
            direction = command[3:]
            print(f"You try to go {direction}...")
            if direction in current_room.exits:
                current_room = current_room.exits[direction]
                current_room.describe()
            else:
                print(f"There is no exit to the {direction}")
        elif command == "quit":
            print("You close your eyes.")
            break
        else:
            print(f"You try to '{command}'. Nothing happens.")

if __name__ == "__main__":
    main()