import tempfile
import unittest
from pathlib import Path

import checker


class CheckerTests(unittest.TestCase):
    def check(self, code, challenge="double", time_limit=10):
        with tempfile.TemporaryDirectory() as folder:
            answer = Path(folder) / "answer.py"
            answer.write_text(code, encoding="utf-8")
            return checker.check(answer, challenge, time_limit, registry="tests.sample_challenges")

    def test_right_answer_passes_even_if_it_prints(self):
        self.assertTrue(self.check("def double(n):\n    print('hi')\n    return n * 2").passed)

    def test_a_pass_reports_how_the_steps_grow(self):
        flat = self.check("def double(n):\n    m = n * 2\n    return m")
        self.assertEqual(flat.growth, [[10, 2], [40, 2], [160, 2]])

    def test_wrong_answer_shows_the_case(self):
        result = self.check("def double(n):\n    return n + 1")
        self.assertEqual(result.status, "wrong")
        self.assertIn("double(0) should return 0, but yours returned 1", result.message)

    def test_forgotten_return_gets_a_hint(self):
        self.assertIn("forget to return", self.check("def double(n):\n    n * 2").message)

    def test_right_value_of_the_wrong_type_is_wrong(self):
        self.assertEqual(self.check("def double(n):\n    return n * 2.0").status, "wrong")

    def test_crash_names_the_line(self):
        result = self.check("def double(n):\n    return n / 0")
        self.assertEqual(result.status, "crash")
        self.assertIn("ZeroDivisionError", result.message)
        self.assertIn("line 2", result.message)

    def test_typo_names_the_line(self):
        result = self.check("x = 1\ndef double(n)\n    return n")
        self.assertEqual(result.status, "crash")
        self.assertIn("line 2", result.message)

    def test_endless_loops_are_stopped(self):
        inside = self.check("def double(n):\n    while True: pass", time_limit=2)
        self.assertEqual(inside.status, "timeout")
        self.assertIn("double(0)", inside.message)
        outside = self.check("while True: pass", time_limit=2)
        self.assertEqual(outside.status, "timeout")

    def test_quitting_does_not_count_as_a_pass(self):
        self.assertEqual(self.check("def double(n):\n    exit()").status, "crash")
        self.assertEqual(self.check("import os\ndef double(n):\n    os._exit(0)").status, "crash")

    def test_correct_but_slow_answer_says_why(self):
        slow = "def double(n):\n    t = 0\n    for i in range(n):\n        t += 2\n    return t"
        result = self.check(slow)
        self.assertEqual(result.status, "slow")
        self.assertIn("more than 50 steps", result.message)

    def test_hiding_the_step_limit_does_not_help(self):
        code = (
            "def double(n):\n    t = 0\n    try:\n        for i in range(n):\n            t += 2\n"
            "    except:\n        pass\n    return n * 2"
        )
        self.assertEqual(self.check(code).status, "slow")

    def test_random_cases_catch_answers_that_only_know_the_examples(self):
        result = self.check("def double(n):\n    return {0: 0, 1: 2, 4: 8}.get(n, 0)")
        self.assertEqual(result.status, "wrong")

    def test_the_same_answer_always_gets_the_same_result(self):
        code = "def double(n):\n    return n * 2 if n < 500 else 0"
        self.assertEqual(self.check(code), self.check(code))

    def test_missing_function_or_file(self):
        self.assertEqual(self.check("def treble(n):\n    return n * 3").status, "missing")
        self.assertEqual(checker.check("no_such_file.py", "double").status, "missing")


if __name__ == "__main__":
    unittest.main()
