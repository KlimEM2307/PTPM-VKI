import unittest
from src.database import DatabaseRepository

class TestDatabase(unittest.TestCase):
    def setUp(self):
        self.db = DatabaseRepository(":memory:")

    def test_add_success(self):
        self.assertTrue(self.db.add(1, "user1", "Hello"))
        self.assertEqual(self.db.get_by_id(1)["message"], "Hello")

    def test_add_duplicate(self):
        self.db.add(1, "user1", "Hello")
        with self.assertRaises(ValueError):
            self.db.add(1, "user2", "World")

    def test_get_by_id_success(self):
        self.db.add(2, "user2", "Test")
        self.assertIsNotNone(self.db.get_by_id(2))

    def test_get_by_id_not_found(self):
        self.assertIsNone(self.db.get_by_id(999))

    def test_get_by_name_success(self):
        self.db.add(3, "user3", "Msg1")
        self.db.add(4, "user3", "Msg2")
        self.assertEqual(len(self.db.get_by_name("user3")), 2)

    def test_get_by_name_not_found(self):
        self.assertEqual(self.db.get_by_name("nobody"), [])

    def test_update_success(self):
        self.db.add(5, "user5", "Old")
        self.assertTrue(self.db.update(5, "New"))
        self.assertEqual(self.db.get_by_id(5)["message"], "New")

    def test_update_non_existent(self):
        self.assertFalse(self.db.update(999, "New"))

    def test_delete_success(self):
        self.db.add(6, "user6", "To delete")
        self.assertTrue(self.db.delete(6))
        self.assertIsNone(self.db.get_by_id(6))

    def test_delete_non_existent(self):
        self.assertFalse(self.db.delete(999))