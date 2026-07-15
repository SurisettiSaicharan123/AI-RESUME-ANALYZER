import sqlite3

DB_NAME = "resume_history.db"

def create_database():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS history(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT,
            score INTEGER,
            skills TEXT,
            missing_skills TEXT,
            upload_date DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def save_history(filename, score, skills, missing_skills):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO history
        (filename, score, skills, missing_skills)
        VALUES (?, ?, ?, ?)
    """,
    (
        filename,
        score,
        ", ".join(skills),
        ", ".join(missing_skills)
    ))

    conn.commit()
    conn.close()


def get_history():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT filename,
               score,
               skills,
               missing_skills,
               upload_date
        FROM history
        ORDER BY upload_date DESC
    """)

    data = cursor.fetchall()

    conn.close()

    return data

def get_total_resumes():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM history")
    total = cursor.fetchone()[0]

    conn.close()
    return total


def get_average_score():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT AVG(score) FROM history")
    avg = cursor.fetchone()[0]

    conn.close()

    return round(avg, 2) if avg else 0


def get_highest_score():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT MAX(score) FROM history")
    highest = cursor.fetchone()[0]

    conn.close()

    return highest if highest else 0