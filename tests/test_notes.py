import sqlite3

import tools.notes as notes


def setup_test_db(tmp_path, monkeypatch):
    db_path = tmp_path / "test_notes.db"
    monkeypatch.setattr(notes, "NOTES_DB_PATH", db_path)
    return db_path


def test_save_and_search_note(tmp_path, monkeypatch):
    setup_test_db(tmp_path, monkeypatch)
    result = notes.save_note("Week 3", "Build an Agno agent with tools", "internship")
    assert "Saved note successfully" in result
    found = notes.search_notes("Agno")
    assert "Week 3" in found
    assert "internship" in found


def test_list_notes_by_category(tmp_path, monkeypatch):
    setup_test_db(tmp_path, monkeypatch)
    notes.save_note("Python", "Practice functions", "study")
    notes.save_note("Agent", "Build a tool-using agent", "project")
    assert "Python" in notes.list_notes(category="study")
    assert "Agent" not in notes.list_notes(category="study")


def test_empty_title_is_rejected(tmp_path, monkeypatch):
    setup_test_db(tmp_path, monkeypatch)
    assert notes.save_note(" ", "Some content").startswith("Error:")
