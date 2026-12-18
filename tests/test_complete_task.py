import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from app.service import complete_task, get_task


class CompleteTaskTests(unittest.TestCase):
    def test_completion_is_saved_and_preserves_other_tasks(self):
        tasks = [
            {"id": 1, "status": "open", "completed_at": None},
            {"id": 2, "status": "open", "completed_at": None},
        ]
        with tempfile.TemporaryDirectory() as directory:
            data_file = Path(directory) / "tasks.json"
            data_file.write_text(json.dumps(tasks), encoding="utf-8")
            with patch("app.store.DATA_FILE", data_file):
                result = complete_task(1)
                self.assertEqual(result["status"], "done")
                saved = get_task(1)
                self.assertEqual(saved["status"], "done")
                self.assertIsNotNone(saved["completed_at"])
                self.assertEqual(get_task(2), tasks[1])

    def test_missing_task_returns_none_without_changing_data(self):
        with tempfile.TemporaryDirectory() as directory:
            data_file = Path(directory) / "tasks.json"
            data_file.write_text("[]", encoding="utf-8")
            with patch("app.store.DATA_FILE", data_file):
                self.assertIsNone(complete_task(99))
                self.assertEqual(json.loads(data_file.read_text(encoding="utf-8")), [])
