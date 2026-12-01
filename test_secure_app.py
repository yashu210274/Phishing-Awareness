import os
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.secure_app import find_user, app_config, public_error_message


class SecureReviewTests(unittest.TestCase):
    def setUp(self):
        self.tempdir = tempfile.TemporaryDirectory()
        self.db_path = Path(self.tempdir.name) / "users.sqlite"
        with sqlite3.connect(self.db_path) as connection:
            connection.execute("CREATE TABLE users (username TEXT, role TEXT)")
            connection.execute("INSERT INTO users VALUES (?, ?)", ("alice", "student"))
        self.env = patch.dict(os.environ, {"TRAINING_DATABASE": str(self.db_path)})
        self.env.start()

    def tearDown(self):
        self.env.stop()
        self.tempdir.cleanup()

    def test_existing_user_lookup(self):
        self.assertEqual(find_user("alice"), ("alice", "student"))

    def test_unknown_user_returns_none(self):
        self.assertIsNone(find_user("nobody"))

    def test_input_is_treated_as_data(self):
        # This string should be treated as a username, not executable SQL.
        self.assertIsNone(find_user("' OR '1'='1"))

    def test_secret_required_and_debug_off(self):
        with patch.dict(os.environ, {"APP_SECRET_KEY": "test-only-secret"}):
            config = app_config()
        self.assertEqual(config["SECRET_KEY"], "test-only-secret")
        self.assertFalse(config["DEBUG"])

    def test_missing_secret_fails_closed(self):
        with patch.dict(os.environ, {}, clear=True):
            with self.assertRaises(RuntimeError):
                app_config()

    def test_generic_error_message(self):
        self.assertNotIn("Traceback", public_error_message())


if __name__ == "__main__":
    unittest.main()
