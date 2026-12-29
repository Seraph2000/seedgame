class Player:
    def __init__(self, name):
        self.name = name
        self.location = "dark room"

    def describe(self):
        print(f"You are {self.name}. You are in the {self.location}.")
