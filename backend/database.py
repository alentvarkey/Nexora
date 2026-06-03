import os
import sqlite3

os.makedirs("data", exist_ok=True)

conn = sqlite3.connect(
    "data/nexora.db",
    check_same_thread=False
)

cursor = conn.cursor()

# Create users table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    name TEXT,

    email TEXT
)
""")

# Create resume scores table
cursor.execute("""
CREATE TABLE IF NOT EXISTS resume_scores (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    username TEXT,

    score TEXT
)
""")

conn.commit()

# Save resume score
def save_resume_score(
    username,
    score
):

    cursor.execute(
        """
        INSERT INTO resume_scores
        (username, score)

        VALUES (?, ?)
        """,
        (username, score)
    )

    conn.commit()

