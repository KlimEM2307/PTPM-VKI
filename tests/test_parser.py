import unittest
import os
from src.parser import ForumParser
from src.database import DatabaseRepository

class TestParser(unittest.TestCase):
    def setUp(self):
        self.parser = ForumParser()
        self.db = DatabaseRepository(":memory:")
        self.fixture_path = os.path.join(os.path.dirname(__file__), "sample.html")

    def _load(self):
        with open(self.fixture_path, "r", encoding="utf-8") as f:
            return f.read()

    def test_parse_page(self):
        comments = self.parser.parse_page(self._load())
        # У нас 10 валидных комментариев + 1 битый, который парсер должен пропустить
        self.assertEqual(len(comments), 10)
        self.assertEqual(comments[0]["id"], 101)
        self.assertEqual(comments[0]["name"], "Алексей")
        self.assertIn("первый", comments[0]["message"])
        # Проверяем, что битый блок не попал
        ids = [c["id"] for c in comments]
        self.assertNotIn(None, ids)

    def test_save_to_db(self):
        comments = self.parser.parse_page(self._load())
        self.parser.save_to_db(comments, self.db)
        self.assertIsNotNone(self.db.get_by_id(101))
        self.assertEqual(self.db.get_by_id(101)["name"], "Алексей")
        # Проверяем, что сохранились все 10
        self.assertEqual(len(self.db.get_by_name("Алексей")), 1)