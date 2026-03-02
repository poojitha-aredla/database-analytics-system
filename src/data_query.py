import sqlite3
import pandas as pd


def fetch_all_students():
    conn = sqlite3.connect("students.db")

    query = "SELECT * FROM students"
    df = pd.read_sql_query(query, conn)

    conn.close()
    return df


def fetch_top_students():
    conn = sqlite3.connect("students.db")

    query = """
        SELECT name, math_score, science_score
        FROM students
        WHERE math_score > 85
        ORDER BY math_score DESC
    """

    df = pd.read_sql_query(query, conn)

    conn.close()
    return df


if __name__ == "__main__":
    print("All Students:")
    print(fetch_all_students())

    print("\nTop Performing Students:")
    print(fetch_top_students())