import random
import tempfile
import unittest
from pathlib import Path

from challenges import BOSSES
from checker import Result
from mentor import Mentor
from progress import Progress


class MentorTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)
        self.now = 0
        self.result = Result("pass", "Every check passed.")
        self.mentor = self.new_session()

    def new_session(self):
        return Mentor(
            Progress(self.folder / "save.json"),
            self.folder / "answers",
            check=self.fake_check,
            clock=lambda: self.now,
            rng=random.Random(1),
        )

    def fake_check(self, path, challenge_id):
        self.now += 5  # checking takes time, which the player shouldn't pay for
        return self.result

    def solve(self, seconds):
        self.mentor.start("fizzbuzz")
        self.now += seconds
        return self.mentor.check()

    def test_personal_best_survives_into_the_next_session(self):
        self.assertIn("Solved in 1:30", self.solve(90))
        self.mentor = self.new_session()
        self.assertIn("best 1:30", self.mentor.talk())
        self.assertIn("new personal best", self.solve(60))
        self.assertIn("still 1:00", self.solve(70))

    def test_failed_check_keeps_the_clock_running_but_not_the_checking_time(self):
        self.mentor.start("fizzbuzz")
        self.result = Result("wrong", "Nope.")
        self.now += 30
        self.assertIn("Nope.", self.mentor.check())
        self.result = Result("pass", "")
        self.now += 30
        self.assertIn("Solved in 1:00", self.mentor.check())

    def test_retry_starts_blank_and_keeps_the_old_answer(self):
        self.mentor.start("fizzbuzz")
        answer = self.folder / "answers" / "fizzbuzz.py"
        answer.write_text("my first try")
        self.mentor.give_up()
        self.mentor.start("fizzbuzz")
        self.assertEqual(answer.read_text(), "")
        self.assertEqual((self.folder / "answers/old/fizzbuzz-1.py").read_text(), "my first try")

    def test_beating_the_boss_saves_a_time(self):
        self.mentor.fight()
        for _ in range(BOSSES["boss1"].rounds):
            self.now += 60
            text = self.mentor.check()
        self.assertIn("crumbles", text)
        self.assertIn("best 3:00", self.new_session().talk())

    def test_running_out_of_time_loses_and_names_the_skill(self):
        self.mentor.fight()
        self.now += BOSSES["boss1"].seconds + 1
        text = self.mentor.check()
        self.assertIn("Time's up", text)
        self.assertIn("Skill to practise", text)
        self.assertIn("nothing to check", self.mentor.check())
        self.assertEqual(self.mentor.progress.best, {})

    def test_big_o_question(self):
        self.result = Result("pass", "", [[1000, 3], [4000, 3]])
        self.assertIn("4,000", self.solve(10))
        self.assertIn("O(n) would mean", self.mentor.answer("4"))
        self.assertIn("answer 1", self.mentor.answer("banana"))
        self.assertIn("Yes, O(1)", self.mentor.answer("1"))

    def test_damaged_save_is_set_aside(self):
        (self.folder / "save.json").write_text("{oops")
        self.assertEqual(Progress(self.folder / "save.json").best, {})
        self.assertEqual((self.folder / "save.json.damaged").read_text(), "{oops")


if __name__ == "__main__":
    unittest.main()
