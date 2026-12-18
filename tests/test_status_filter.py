import unittest
from unittest.mock import patch

from app.schemas import TaskStatus
from app.service import list_tasks


class StatusFilterTests(unittest.TestCase):
    def setUp(self):
        self.tasks = [
            {"id": 1, "status": "open"},
            {"id": 2, "status": "done"},
            {"id": 3, "status": "open"},
        ]
        self.load_tasks = patch("app.service.load_tasks", return_value=self.tasks)
        self.load_tasks.start()
        self.addCleanup(self.load_tasks.stop)

    def test_open_returns_only_open_tasks(self):
        self.assertEqual([task["id"] for task in list_tasks(status=TaskStatus.open)], [1, 3])

    def test_done_returns_only_done_tasks(self):
        self.assertEqual([task["id"] for task in list_tasks(status=TaskStatus.done)], [2])

    def test_no_status_returns_all_tasks(self):
        self.assertEqual(list_tasks(), self.tasks)


if __name__ == "__main__":
    unittest.main()
