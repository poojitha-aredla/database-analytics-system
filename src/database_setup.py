import sqlite3


def create_database():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            math_score INTEGER,
            science_score INTEGER,
            attendance REAL
        )
    """)

    # Clear old data before inserting
    cursor.execute("DELETE FROM students")

    sample_data = [
        ("Aarav", 85, 90, 92.5),
        ("Diya", 78, 88, 85.0),
        ("Rohan", 92, 95, 96.0),
        ("Ananya", 70, 75, 80.0),
        ("Karthik", 88, 84, 90.0)
    ]

    cursor.executemany("""
        INSERT INTO students (name, math_score, science_score, attendance)
        VALUES (?, ?, ?, ?)
    """, sample_data)

    conn.commit()
    conn.close()

    print("Database reset and sample data inserted successfully.")


if __name__ == "__main__":
    create_database()