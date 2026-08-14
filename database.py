# ========================================
# KAVACH PRO
# MySQL Database
# database.py
# ========================================

from logging import root
import os

import mysql.connector
from dotenv import load_dotenv


load_dotenv()


DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = int(os.getenv("DB_PORT", "3306"))
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")
DB_NAME = os.getenv("DB_NAME", "kavach")


def _server_connection():
    """Connect to MySQL without selecting a database."""
    return mysql.connector.connect(
        host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        password=DB_PASSWORD,
    )


def get_connection():
    """Return a connection to the Kavach MySQL database."""
    return mysql.connector.connect(
        host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME,
    )


def create_table():
    """Create the database and password history table if needed."""
    conn = _server_connection()
    cursor = conn.cursor()

    cursor.execute(
        f"CREATE DATABASE IF NOT EXISTS `{DB_NAME}` "
        "CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci"
    )

    cursor.close()
    conn.close()

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS password_history (
            id INT AUTO_INCREMENT PRIMARY KEY,
            score INT NOT NULL,
            strength VARCHAR(50) NOT NULL,
            entropy DOUBLE NOT NULL,
            crack_time VARCHAR(255) NOT NULL,
            breached BOOLEAN NOT NULL DEFAULT FALSE,
            grade VARCHAR(10) NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )

    conn.commit()
    cursor.close()
    conn.close()


def save_result(score, strength, entropy, crack_time, breached, grade):
    """Save one password analysis result."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO password_history
            (score, strength, entropy, crack_time, breached, grade)
        VALUES (%s, %s, %s, %s, %s, %s)
        """,
        (
            int(score),
            str(strength),
            float(entropy),
            str(crack_time),
            int(bool(breached)),
            str(grade),
        ),
    )

    conn.commit()
    cursor.close()
    conn.close()


def _count(query):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(query)
    value = cursor.fetchone()[0]
    cursor.close()
    conn.close()
    return int(value or 0)


def total_checks():
    return _count("SELECT COUNT(*) FROM password_history")


def strong_passwords():
    return _count(
        "SELECT COUNT(*) FROM password_history WHERE score >= 5"
    )


def medium_passwords():
    return _count(
        "SELECT COUNT(*) FROM password_history WHERE score = 4"
    )


def weak_passwords():
    return _count(
        "SELECT COUNT(*) FROM password_history WHERE score <= 3"
    )


def breached_passwords():
    return _count(
        "SELECT COUNT(*) FROM password_history WHERE breached = 1"
    )


def average_entropy():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT AVG(entropy) FROM password_history")
    avg = cursor.fetchone()[0]
    cursor.close()
    conn.close()
    return round(float(avg or 0), 2)
