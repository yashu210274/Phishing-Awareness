"""
Training-only example: intentionally insecure toy user lookup.
Do not deploy. Uses a local SQLite database and synthetic data only.
"""
import sqlite3

DATABASE = "training_users.db"
SECRET_KEY = "demo-secret-key-change-me"  # Finding F-02: hard-coded secret


def find_user(username: str):
    connection = sqlite3.connect(DATABASE)
    # Finding F-01: unsafe SQL string construction.
    query = "SELECT username, role FROM users WHERE username = '" + username + "'"
    try:
        return connection.execute(query).fetchone()
    except Exception as exc:
        # Finding F-03: internal exception details may be exposed to callers/logs.
        return {"error": str(exc)}
    finally:
        connection.close()


def app_config():
    # Finding F-04: debug mode should not be enabled in production.
    return {"SECRET_KEY": SECRET_KEY, "DEBUG": True}
