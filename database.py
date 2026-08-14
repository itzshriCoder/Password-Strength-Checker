# ========================================
# KAVACH PRO
# MySQL Database
# database.py
# ========================================

import mysql.connector


# ========================================
# DATABASE CONFIGURATION
# ========================================

DB_CONFIG = {
    "host": "localhost",
    "port": 3306,
    "user": "root",
    "password": "Sudhanshu@10",
    "database": "kavach"
}


# ========================================
# GET DATABASE CONNECTION
# ========================================

def get_connection():

    return mysql.connector.connect(
        **DB_CONFIG
    )


# ========================================
# CREATE TABLE
# ========================================

def create_table():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS password_history (

            id INT AUTO_INCREMENT PRIMARY KEY,

            score INT,

            strength VARCHAR(50),

            entropy DOUBLE,

            crack_time VARCHAR(255),

            breached BOOLEAN,

            grade VARCHAR(10),

            created_at TIMESTAMP
                DEFAULT CURRENT_TIMESTAMP

        )
    """)

    conn.commit()

    cursor.close()

    conn.close()


# ========================================
# SAVE RESULT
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

    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO password_history
        (
            score,
            strength,
            entropy,
            crack_time,
            breached,
            grade
        )
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (
        score,
        strength,
        entropy,
        crack_time,
        int(breached),
        grade
    ))

    conn.commit()

    cursor.close()

    conn.close()


# ========================================
# TOTAL CHECKS
# ========================================

def total_checks():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM password_history
    """)

    total = cursor.fetchone()[0]

    cursor.close()

    conn.close()

    return total


# ========================================
# STRONG PASSWORDS
# ========================================

def strong_passwords():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM password_history
        WHERE score >= 5
    """)

    total = cursor.fetchone()[0]

    cursor.close()

    conn.close()

    return total


# ========================================
# MEDIUM PASSWORDS
# ========================================

def medium_passwords():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM password_history
        WHERE score = 4
    """)

    total = cursor.fetchone()[0]

    cursor.close()

    conn.close()

    return total


# ========================================
# WEAK PASSWORDS
# ========================================

def weak_passwords():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM password_history
        WHERE score <= 3
    """)

    total = cursor.fetchone()[0]

    cursor.close()

    conn.close()

    return total


# ========================================
# BREACHED PASSWORDS
# ========================================

def breached_passwords():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM password_history
        WHERE breached = 1
    """)

    total = cursor.fetchone()[0]

    cursor.close()

    conn.close()

    return total


# ========================================
# AVERAGE ENTROPY
# ========================================

def average_entropy():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        SELECT AVG(entropy)
        FROM password_history
    """)

    avg = cursor.fetchone()[0]

    cursor.close()

    conn.close()

    return round(
        avg or 0,
        2
    )