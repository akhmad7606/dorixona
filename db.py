"""Ma'lumotlar bazasi sxemasi va ulanish."""
import sqlite3

SXEMA = """
CREATE TABLE IF NOT EXISTS foydalanuvchi(
    login TEXT PRIMARY KEY, parol BLOB NOT NULL, rol TEXT NOT NULL,
    xato INTEGER DEFAULT 0, blok_vaqti REAL DEFAULT 0);
CREATE TABLE IF NOT EXISTS dori(
    id INTEGER PRIMARY KEY, nom TEXT NOT NULL, narx INTEGER NOT NULL,
    qoldiq INTEGER NOT NULL CHECK(qoldiq >= 0), muddat TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS jurnal(
    id INTEGER PRIMARY KEY, vaqt TEXT DEFAULT CURRENT_TIMESTAMP,
    login TEXT, amal TEXT);
"""


def ulan(yol=":memory:"):
    db = sqlite3.connect(yol)
    db.executescript(SXEMA)
    return db
