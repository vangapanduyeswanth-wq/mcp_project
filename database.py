import sqlite3


def create_database():
    conn = sqlite3.connect("student.db")

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            course TEXT NOT NULL,
            city TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def add_sample_data():
    conn = sqlite3.connect("student.db")

    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM students")
    count = cursor.fetchone()[0]

    if count == 0:
        students = [
            ("Yeswanth", "AI/ML", "Hyderabad"),
            ("Rahul", "Python", "Bangalore"),
            ("Priya", "Data Science", "Chennai")
        ]

        cursor.executemany(
            "INSERT INTO students (name, course, city) VALUES (?, ?, ?)",
            students
        )

        conn.commit()

    conn.close()


if __name__ == "__main__":
    create_database()
    add_sample_data()

    print("Database created successfully")