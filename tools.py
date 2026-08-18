import sqlite3


def get_student(name: str) -> str:
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT id, name, course, city
        FROM students
        WHERE name = ? COLLATE NOCASE
        """,
        (name,)
    )

    student = cursor.fetchone()
    conn.close()

    if student is None:
        return "Student not found"

    return (
        f"ID: {student[0]}, "
        f"Name: {student[1]}, "
        f"Course: {student[2]}, "
        f"City: {student[3]}"
    )


def get_all_students() -> str:
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id, name, course, city FROM students"
    )

    students = cursor.fetchall()
    conn.close()

    if not students:
        return "No students found"

    result = []

    for student in students:
        result.append(
            f"ID: {student[0]}, "
            f"Name: {student[1]}, "
            f"Course: {student[2]}, "
            f"City: {student[3]}"
        )

    return "\n".join(result)


def create_student(name: str, course: str, city: str) -> str:
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO students (name, course, city)
        VALUES (?, ?, ?)
        """,
        (name, course, city)
    )

    conn.commit()
    conn.close()

    return f"{name} added successfully"


def remove_student(name: str) -> str:
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM students WHERE name = ? COLLATE NOCASE",
        (name,)
    )

    deleted = cursor.rowcount

    conn.commit()
    conn.close()

    if deleted == 0:
        return "Student not found"

    return f"{name} deleted successfully"