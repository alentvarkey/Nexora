import sqlite3

# Connect database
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

# Fetch all resume scores
def get_resume_scores():

    cursor.execute(
        "SELECT * FROM resume_scores"
    )

    return cursor.fetchall()