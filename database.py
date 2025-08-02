import sqlite3
import os

DB_PATH = '.db/haydn.db'


def init_database():
    """Initialize database if it doesn't exist."""
    # Create .db directory if it doesn't exist
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

    if not os.path.exists(DB_PATH):
        create_and_seed_database()


def create_and_seed_database():
    """Create the database with tables and insert sample data."""
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()

        # Create albums table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS albums (
                number INTEGER PRIMARY KEY,
                title TEXT
            )
        ''')

        # Create symphonies table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS symphonies (
                number INTEGER PRIMARY KEY,
                album INTEGER,
                key TEXT,
                nickname TEXT,
                FOREIGN KEY (album) REFERENCES albums (number)
            )
        ''')

        # Sample albums data
        sample_albums = [
            (1, "La Passione"),
            (2, "Il filosofo"),
            (3, "Solo e pensoso"),
            (4, None),  # Album with no title
        ]

        # Sample symphonies data
        sample_symphonies = [
            (39, 1, "G minor", None),
            (49, 1, "F minor", "La Passione"),
            (1, 1, "D major", None),
            (46, 2, "B major", None),
            (22, 2, "E♭ major", "Der Philosoph"),
            (47, 2, "G major", None),
            (2, None, "C major", None),  # No album assigned
        ]

        # Insert sample data
        cursor.executemany('INSERT OR IGNORE INTO albums VALUES (?, ?)', sample_albums)
        cursor.executemany('INSERT OR IGNORE INTO symphonies VALUES (?, ?, ?, ?)', sample_symphonies)

        conn.commit()


def get_albums(number=None, symphony=None):
    """Get albums from the database with optional filtering."""
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()

        if symphony is not None:
            # Find album containing the given symphony
            cursor.execute('''
                SELECT DISTINCT a.number, a.title
                FROM albums a
                JOIN symphonies s ON a.number = s.album
                WHERE s.number = ?
                ORDER BY a.number
            ''', (symphony,))
        elif number is not None:
            cursor.execute('SELECT number, title FROM albums WHERE number = ? ORDER BY number', (number,))
        else:
            cursor.execute('SELECT number, title FROM albums ORDER BY number')

        return cursor.fetchall()


def get_symphonies(number=None):
    """Get symphonies from the database with optional filtering."""
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()

        if number is not None:
            cursor.execute('SELECT number, album, key, nickname FROM symphonies WHERE number = ? ORDER BY number', (number,))
        else:
            cursor.execute('SELECT number, album, key, nickname FROM symphonies ORDER BY number')

        return cursor.fetchall()
