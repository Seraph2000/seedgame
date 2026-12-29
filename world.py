class Room:
    def __init__(self, name, description):
        self.name = name
        self.description = description
        self.exits = {}

    def describe(self):
        print(f"\n{self.name.upper()}")
        print(self.description)
        print(f"Exits: {', '.join(self.exits.keys())}")

    def __repr__(self):
        return f"Room({self.name})"

def build_world():
    dark_room = Room("dark room", "Stone walls. A cold floor. A single door to the North.")
    corridor = Room("corridor", "A long corridor. Torches flicker on the walls.")

    dark_room.exits["north"] = corridor
    corridor.exits["south"] = dark_room

    return dark_room


if __name__ == "__main__":
    print(build_world())