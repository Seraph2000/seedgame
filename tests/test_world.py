import unittest

from main import Game
from parser import parse


class ParserTests(unittest.TestCase):
    def test_splits_verb_from_the_rest(self):
        self.assertEqual(parse("  Pick UP torch "), ("pick", "up torch"))
        self.assertEqual(parse("look"), ("look", ""))
        self.assertEqual(parse("   "), ("", ""))


class WalkingTests(unittest.TestCase):
    def setUp(self):
        self.game = Game("Ada", mentor=None)

    def test_who_am_i_follows_the_player(self):
        self.assertIn("dark room", self.game.handle("who am i"))
        self.game.handle("go north")
        self.assertIn("corridor", self.game.handle("who am i"))
        self.game.handle("go south")
        self.assertIn("dark room", self.game.handle("who am i"))

    def test_missing_exit_leaves_the_player_where_they_are(self):
        self.assertIn("no exit", self.game.handle("go up"))
        self.assertIn("dark room", self.game.handle("who am i"))

    def test_odd_input_is_handled(self):
        self.assertIn("Go where", self.game.handle("go"))
        self.assertIn("Nothing happens", self.game.handle("dance"))
        self.assertIn("help", self.game.handle(""))

    def test_mentor_only_answers_in_the_training_hall(self):
        self.assertIn("isn't here", self.game.handle("talk"))
        self.game.handle("go north")
        self.assertIn("mentor is here", self.game.handle("go east"))

    def test_quit_stops_the_game(self):
        self.game.handle("quit")
        self.assertFalse(self.game.running)


if __name__ == "__main__":
    unittest.main()
