"""Local account store. Never import credentials from the retired JSON file."""
import os
import sqlite3
from contextlib import closing
from pathlib import Path

from werkzeug.security import check_password_hash, generate_password_hash


class Database:
    def __init__(self, path=None):
        default = Path(__file__).resolve().parent / "instance" / "accounts.sqlite3"
        self.path = Path(path or os.environ.get("ACCOUNT_DB") or default)
        self.path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("""CREATE TABLE IF NOT EXISTS accounts (
                email TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                password_hash TEXT NOT NULL
            )""")

    def insert(self, name, email, password):
        if not (name and name.strip() and email and email.strip() and password):
            return False
        hashed = generate_password_hash(password, method="scrypt")
        with closing(sqlite3.connect(self.path)) as db, db:
            result = db.execute(
                "INSERT INTO accounts(email,name,password_hash) VALUES (?,?,?) "
                "ON CONFLICT(email) DO NOTHING",
                (email.strip().casefold(), name.strip(), hashed),
            )
            return result.rowcount == 1

    def search(self, email, password):
        if not email or not password:
            return False
        with closing(sqlite3.connect(self.path)) as db:
            row = db.execute("SELECT password_hash FROM accounts WHERE email=?",
                             (email.strip().casefold(),)).fetchone()
        return bool(row and check_password_hash(row[0], password))
