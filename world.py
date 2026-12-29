class Room:
    def __init__(self, name, description):
        self.name = name
        self.description = description
        self.exits = {}
        self.has_mentor = False

    def describe(self):
        exits = ", ".join(self.exits)
        text = f"{self.name.upper()}\n{self.description}\nExits: {exits}"
        if self.has_mentor:
            text += "\nThe mentor is here. You could talk."
        return text

    def __repr__(self):
        return f"Room({self.name})"


OPPOSITE = {"north": "south", "south": "north", "east": "west", "west": "east"}


def connect(room, direction, other):
    """Link two rooms both ways."""
    room.exits[direction] = other
    other.exits[OPPOSITE[direction]] = room


def build_world():
    """Build the rooms and return the one the player starts in."""
    dark_room = Room("dark room", "Stone walls. A cold floor. A single door to the north.")
    corridor = Room("corridor", "A long corridor. Torches flicker on the walls.")

    hall = Room("training hall", "Chalk dust. Rows of empty desks. A clock on the wall.")
    hall.has_mentor = True

    connect(dark_room, "north", corridor)
    connect(corridor, "east", hall)

    return dark_room
