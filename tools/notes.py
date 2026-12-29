"""SQLite-backed note tools for saving and retrieving user notes."""
import sqlite3
from contextlib import contextmanager

from config import NOTES_DB_PATH


@contextmanager
def _connect():
    """Open, initialize, commit/rollback, and always close the notes connection."""
    NOTES_DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(NOTES_DB_PATH, timeout=10)
    connection.row_factory = sqlite3.Row
    try:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                content TEXT NOT NULL,
                category TEXT NOT NULL DEFAULT 'general',
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        yield connection
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


def save_note(title: str, content: str, category: str = "general") -> str:
    """Save a note to the persistent SQLite notes database.

    Args:
        title: Short descriptive title for the note.
        content: The note content to preserve.
        category: Optional category such as study, work, project, or personal.
    """
    title = title.strip()
    content = content.strip()
    category = category.strip() or "general"

    if not title:
        return "Error: note title cannot be empty."
    if not content:
        return "Error: note content cannot be empty."
    if len(title) > 150 or len(content) > 10000 or len(category) > 60:
        return "Error: title, content, or category exceeds the allowed length."

    try:
        with _connect() as conn:
            cursor = conn.execute(
                "INSERT INTO notes (title, content, category) VALUES (?, ?, ?)",
                (title, content, category),
            )
            note_id = cursor.lastrowid
            row = conn.execute("SELECT * FROM notes WHERE id = ?", (note_id,)).fetchone()
        return (
            f"Saved note successfully. ID: {row['id']} | Title: {row['title']} | "
            f"Category: {row['category']} | Created: {row['created_at']}"
        )
    except sqlite3.Error as exc:
        return f"Database error while saving note: {exc}"


def search_notes(query: str, limit: int = 10) -> str:
    """Search saved notes by matching text in the title or content.

    Args:
        query: Keyword or phrase to search for.
        limit: Maximum number of matching notes to return (1 to 50).
    """
    query = query.strip()
    if not query:
        return "Error: provide a keyword or phrase to search for."
    limit = max(1, min(int(limit), 50))
    try:
        with _connect() as conn:
            rows = conn.execute(
                """
                SELECT id, title, content, category, created_at
                FROM notes
                WHERE title LIKE ? OR content LIKE ?
                ORDER BY id DESC
                LIMIT ?
                """,
                (f"%{query}%", f"%{query}%", limit),
            ).fetchall()
        if not rows:
            return f"No notes found matching '{query}'."
        return "\n".join(
            f"ID: {r['id']} | {r['title']} [{r['category']}] | "
            f"{r['created_at']}\n{r['content']}"
            for r in rows
        )
    except sqlite3.Error as exc:
        return f"Database error while searching notes: {exc}"


def list_notes(category: str = "", limit: int = 10) -> str:
    """List the most recently saved notes, optionally filtered by category.

    Args:
        category: Optional exact category filter. Leave blank to list all categories.
        limit: Maximum number of notes to return (1 to 50).
    """
    category = category.strip()
    limit = max(1, min(int(limit), 50))
    try:
        with _connect() as conn:
            if category:
                rows = conn.execute(
                    """
                    SELECT id, title, content, category, created_at
                    FROM notes WHERE category = ?
                    ORDER BY id DESC LIMIT ?
                    """,
                    (category, limit),
                ).fetchall()
            else:
                rows = conn.execute(
                    """
                    SELECT id, title, content, category, created_at
                    FROM notes ORDER BY id DESC LIMIT ?
                    """,
                    (limit,),
                ).fetchall()
        if not rows:
            return "No saved notes found."
        return "\n".join(
            f"ID: {r['id']} | {r['title']} [{r['category']}] | "
            f"{r['created_at']}\n{r['content']}"
            for r in rows
        )
    except sqlite3.Error as exc:
        return f"Database error while listing notes: {exc}"
