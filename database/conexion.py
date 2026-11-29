import sqlite3
from pathlib import Path

DB_NAME = Path(__file__).parent / "inventario.db"


def get_connection():
    return sqlite3.connect(DB_NAME)
