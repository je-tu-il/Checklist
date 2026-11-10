import unittest
from core_engine import calculate_checklist_completion

class TestChecklist(unittest.TestCase):
    def test_completion(self):
        tasks = [{"name": "Sport", "done": True}, {"name": "Lecture", "done": False}]
        res = calculate_checklist_completion(tasks)
        self.assertEqual(res["percentage"], 50.0)

if __name__ == "__main__":
    unittest.main()
