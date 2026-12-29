class Player:
    def __init__(self, name, room):
        self.name = name
        self.room = room

    def go(self, direction):
        """Move through an exit. Return False if there isn't one."""
        if direction not in self.room.exits:
            return False
        self.room = self.room.exits[direction]
        return True

    def describe(self):
        return f"You are {self.name}. You are in the {self.room.name}."
