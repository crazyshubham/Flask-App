import os
import unittest
from tempfile import TemporaryDirectory
from pathlib import Path

from db import Database


class Accounts(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / "accounts.db"
        self.db = Database(self.path)

    def test_persistence_and_hashing(self):
        password = "example-test-password"
        self.assertTrue(self.db.insert("A", "a@example.org", password))
        self.assertNotIn(password.encode(), self.path.read_bytes())
        self.assertTrue(Database(self.path).search("A@example.org", password))
        self.assertFalse(self.db.search("a@example.org", "wrong"))
        self.assertFalse(self.db.search("unknown@example.org", password))

    def test_duplicate_and_empty(self):
        self.assertFalse(self.db.insert("A", "a@example.org", ""))
        self.assertTrue(self.db.insert("A", "a@example.org", "one"))
        self.assertFalse(self.db.insert("B", " A@example.org ", "two"))
        self.assertTrue(self.db.search("a@example.org", "one"))
