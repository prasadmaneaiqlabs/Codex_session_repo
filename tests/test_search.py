import unittest
from unittest.mock import patch

from app.schemas import TaskStatus
from app.service import list_tasks


class SearchTests(unittest.TestCase):
    def setUp(self):
        self.tasks = [
            {"id": 1, "title": "Launch plan", "description": "Prepare notes", "status": "open"},
            {"id": 2, "title": "Review", "description": "Check LAUNCH report", "status": "done"},
            {"id": 3, "title": "Workshop", "description": "Prepare agenda", "status": "open"},
        ]
        patcher = patch("app.service.load_tasks", return_value=self.tasks)
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_search_matches_title_and_description_case_insensitively(self):
        self.assertEqual([task["id"] for task in list_tasks(q="launch")], [1, 2])

    def test_search_combines_with_status(self):
        self.assertEqual([task["id"] for task in list_tasks(status=TaskStatus.open, q="LAUNCH")], [1])

    def test_search_with_no_match_returns_empty(self):
        self.assertEqual(list_tasks(q="missing"), [])

    def test_no_search_returns_all(self):
        self.assertEqual(list_tasks(), self.tasks)
