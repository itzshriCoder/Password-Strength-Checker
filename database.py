import sqlite3

DATABASE = "kavach.db"


def get_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def create_table():
    conn = get_connection()

    conn.execute("""
   CREATE TABLE IF NOT EXISTS password_history (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    score INTEGER,

    strength TEXT,

    entropy REAL,

    crack_time TEXT,

    breached INTEGER,

    grade TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

)
    """)

    conn.commit()
    conn.close()



def save_result(score, strength, entropy, crack_time, breached, grade):

    conn = get_connection()

    conn.execute("""
        INSERT INTO password_history
        (score, strength, entropy, crack_time, breached, grade)
        VALUES (?,?,?,?,?,?)
    """, (score, strength, entropy, crack_time, int(breached), grade))

    conn.commit()
    conn.close()



def total_checks():

    conn = get_connection()

    total = conn.execute(
        "SELECT COUNT(*) FROM password_history"
    ).fetchone()[0]

    conn.close()

    return total


def strong_passwords():

    conn = get_connection()

    total = conn.execute("""
        SELECT COUNT(*)
        FROM password_history
        WHERE score >= 5
    """).fetchone()[0]

    conn.close()

    return total


def medium_passwords():

    conn = get_connection()

    total = conn.execute("""
        SELECT COUNT(*)
        FROM password_history
        WHERE score = 4
    """).fetchone()[0]

    conn.close()

    return total

def weak_passwords():

    conn = get_connection()

    total = conn.execute("""
        SELECT COUNT(*)
        FROM password_history
        WHERE score <= 3
    """).fetchone()[0]

    conn.close()

    return total

def breached_passwords():

    conn = get_connection()

    total = conn.execute("""
        SELECT COUNT(*)
        FROM password_history
        WHERE breached = 1
    """).fetchone()[0]

    conn.close()

    return total


def average_entropy():

    conn = get_connection()

    avg = conn.execute("""
        SELECT AVG(entropy)
        FROM password_history
    """).fetchone()[0]

    conn.close()

    return round(avg or 0, 2)