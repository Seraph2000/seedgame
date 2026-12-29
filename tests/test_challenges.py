import unittest

from challenges import ALL, CHALLENGES
from mentor import BIG_O_CHOICES


class ChallengeTests(unittest.TestCase):
    def test_reference_solutions_agree_with_the_cases(self):
        for challenge in ALL.values():
            for args, expected in challenge.cases:
                with self.subTest(challenge=challenge.id, args=args):
                    self.assertEqual(challenge.slow(*args), expected)

    def test_story_names_the_function_to_write(self):
        for challenge in ALL.values():
            self.assertIn(f"{challenge.function}(", challenge.story)

    def test_big_o_answer_is_one_of_the_choices(self):
        for challenge in CHALLENGES.values():
            self.assertIn(challenge.big_o, BIG_O_CHOICES)
            self.assertTrue(challenge.why)
            self.assertGreater(len(challenge.growth), 2)


if __name__ == "__main__":
    unittest.main()
