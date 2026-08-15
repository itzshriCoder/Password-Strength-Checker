import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_NAME = os.getenv("DB_NAME", "postgres")


def get_connection():
    return psycopg2.connect(
        host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        password=DB_PASSWORD,
        dbname=DB_NAME,
        sslmode="require"
    )


def create_table():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS password_history (
        id BIGSERIAL PRIMARY KEY,
        score INTEGER NOT NULL,
        strength VARCHAR(50) NOT NULL,
        entropy DOUBLE PRECISION NOT NULL,
        crack_time VARCHAR(255) NOT NULL,
        breached BOOLEAN NOT NULL DEFAULT FALSE,
        grade VARCHAR(10) NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """)

    conn.commit()
    cur.close()
    conn.close()


def save_result(score, strength, entropy, crack_time, breached, grade):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO password_history
        (score, strength, entropy, crack_time, breached, grade)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (
        int(score),
        strength,
        float(entropy),
        crack_time,
        bool(breached),
        grade
    ))

    conn.commit()
    cur.close()
    conn.close()


def _count(query):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(query)
    value = cur.fetchone()[0]
    cur.close()
    conn.close()
    return int(value or 0)


def total_checks():
    return _count("SELECT COUNT(*) FROM password_history")


def strong_passwords():
    return _count("SELECT COUNT(*) FROM password_history WHERE score >= 5")


def medium_passwords():
    return _count("SELECT COUNT(*) FROM password_history WHERE score = 4")


def weak_passwords():
    return _count("SELECT COUNT(*) FROM password_history WHERE score <= 3")


def breached_passwords():
    return _count("SELECT COUNT(*) FROM password_history WHERE breached = TRUE")


def average_entropy():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT AVG(entropy) FROM password_history")
    avg = cur.fetchone()[0]

    cur.close()
    conn.close()

    return round(float(avg or 0), 2)