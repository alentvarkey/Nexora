from backend.database import cursor

def get_resume_scores():

    cursor.execute(
        "SELECT * FROM resume_scores"
    )

    return cursor.fetchall()