import unittest
from scheduler import schedule, load_tasks


class ScheduleTests(unittest.TestCase):
    def test_dependency_comes_first(self):
        self.assertEqual(schedule({"b": (1, ["a"]), "a": (5, [])}), ["a", "b"])

    def test_priority_breaks_ties(self):
        self.assertEqual(schedule({"low": (9, []), "high": (1, [])}), ["high", "low"])

    def test_cycle(self):
        with self.assertRaises(ValueError):
            schedule({"a": (1, ["b"]), "b": (1, ["a"])})

    def test_unknown_dependency(self):
        with self.assertRaises(ValueError):
            schedule({"a": (1, ["x"])})


    def test_load_tasks(self):
        tasks = load_tasks("tasks.json")
        self.assertEqual(schedule(tasks), ["design", "build", "test"])


if __name__ == "__main__":
    unittest.main()
