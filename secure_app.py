"""
Remediated training example: safer user lookup using SQLite parameters.
This is a small demonstration, not a complete production web application.
"""
import os
import sqlite3
from pathlib import Path

DATABASE = Path(os.environ.get("TRAINING_DATABASE", "training_users.db"))


def find_user(username: str):
    """Return a user record or None. Never concatenate user input into SQL."""
    with sqlite3.connect(DATABASE) as connection:
        row = connection.execute(
            "SELECT username, role FROM users WHERE username = ?",
            (username,),
        ).fetchone()
    return row


def app_config():
    """Load secrets from environment; keep debug disabled by default."""
    secret_key = os.environ.get("APP_SECRET_KEY")
    if not secret_key:
        raise RuntimeError("APP_SECRET_KEY must be configured")
    return {"SECRET_KEY": secret_key, "DEBUG": False}


def public_error_message():
    """Return a generic message; detailed exceptions belong in protected logs."""
    return "Request could not be completed. Please try again."
