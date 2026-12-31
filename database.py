import sqlite3

DATABASE = "students.db"

def get_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection

def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                course TEXT NOT NULL,
                marks REAL NOT NULL DEFAULT 0,
                attendance REAL NOT NULL DEFAULT 0,
                grade TEXT NOT NULL DEFAULT 'F',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
