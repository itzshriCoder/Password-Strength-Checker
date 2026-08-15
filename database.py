# ========================================
# KAVACH PRO
# SQLite DATABASE
# ========================================

import sqlite3


# ========================================
# DATABASE FILE
# ========================================

DATABASE = "kavach.db"


# ========================================
# DATABASE CONNECTION
# ========================================

def get_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# ========================================
# CREATE TABLE
# ========================================

def create_table():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS password_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            score INTEGER NOT NULL,
            strength TEXT NOT NULL,
            entropy REAL NOT NULL,
            crack_time TEXT NOT NULL,
            breached INTEGER NOT NULL DEFAULT 0,
            grade TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    cur.close()
    conn.close()


# ========================================
# SAVE PASSWORD RESULT
# ========================================

def save_result(
    score,
    strength,
    entropy,
    crack_time,
    breached,
    grade
):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO password_history
        (
            score,
            strength,
            entropy,
            crack_time,
            breached,
            grade
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        int(score),
        strength,
        float(entropy),
        crack_time,
        1 if breached else 0,
        grade
    ))

    conn.commit()
    cur.close()
    conn.close()


# ========================================
# COUNT HELPER
# ========================================

def _count(query):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(query)

    value = cur.fetchone()[0]

    cur.close()
    conn.close()

    return int(value or 0)


# ========================================
# TOTAL CHECKS
# ========================================

def total_checks():

    return _count("""
        SELECT COUNT(*)
        FROM password_history
    """)


# ========================================
# STRONG PASSWORDS
# ========================================

def strong_passwords():

    return _count("""
        SELECT COUNT(*)
        FROM password_history
        WHERE score >= 5
    """)


# ========================================
# MEDIUM PASSWORDS
# ========================================

def medium_passwords():

    return _count("""
        SELECT COUNT(*)
        FROM password_history
        WHERE score = 4
    """)


# ========================================
# WEAK PASSWORDS
# ========================================

def weak_passwords():

    return _count("""
        SELECT COUNT(*)
        FROM password_history
        WHERE score <= 3
    """)


# ========================================
# BREACHED PASSWORDS
# ========================================

def breached_passwords():

    return _count("""
        SELECT COUNT(*)
        FROM password_history
        WHERE breached = 1
    """)


# ========================================
# AVERAGE ENTROPY
# ========================================

def average_entropy():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT AVG(entropy)
        FROM password_history
    """)

    avg = cur.fetchone()[0]

    cur.close()
    conn.close()

    return round(float(avg or 0), 2)