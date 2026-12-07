
import sqlite3

def create_table():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            roll_no TEXT,
            email TEXT,
            branch TEXT,
            year TEXT,
            cgpa REAL,
            skills TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS companies (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company_name TEXT,
            job_role TEXT,
            required_skills TEXT,
            min_cgpa REAL
        )
    """)

    conn.commit()
    conn.close()

create_table()
