from mcp.server.mcpserver import MCPServer

from tools import (
    get_student,
    get_all_students,
    create_student,
    remove_student
)


mcp = MCPServer("Student Assistant")


@mcp.tool()
def student_details(name: str) -> str:
    """Get information about a student using their name."""

    return get_student(name)


@mcp.tool()
def list_students() -> str:
    """Get a list of all students."""

    return get_all_students()


@mcp.tool()
def add_student(
    name: str,
    course: str,
    city: str
) -> str:
    """Add a new student."""

    return create_student(
        name,
        course,
        city
    )


@mcp.tool()
def delete_student(name: str) -> str:
    """Delete a student using their name."""

    return remove_student(name)


if __name__ == "__main__":
    mcp.run()