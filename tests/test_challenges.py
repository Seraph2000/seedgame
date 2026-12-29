import unittest

from challenges import CHALLENGES


class ChallengeTests(unittest.TestCase):
    def test_reference_solutions_agree_with_the_cases(self):
        for challenge in CHALLENGES.values():
            for args, expected in challenge.cases:
                with self.subTest(challenge=challenge.id, args=args):
                    self.assertEqual(challenge.slow(*args), expected)

    def test_story_names_the_function_to_write(self):
        for challenge in CHALLENGES.values():
            self.assertIn(f"{challenge.function}(", challenge.story)


if __name__ == "__main__":
    unittest.main()
