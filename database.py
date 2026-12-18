"""Database helpers for the Campus Event & Club Portal (SQLite)."""
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "portal.db"

SCHEMA = """
CREATE TABLE IF NOT EXISTS events (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    title       TEXT NOT NULL,
    club        TEXT NOT NULL,
    category    TEXT NOT NULL,
    event_date  TEXT NOT NULL,
    venue       TEXT NOT NULL,
    description TEXT NOT NULL,
    capacity    INTEGER NOT NULL DEFAULT 100
);

CREATE TABLE IF NOT EXISTS registrations (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    event_id    INTEGER NOT NULL REFERENCES events(id),
    name        TEXT NOT NULL,
    reg_number  TEXT NOT NULL,
    email       TEXT NOT NULL,
    role        TEXT NOT NULL CHECK (role IN ('Attendee', 'Volunteer')),
    created_at  TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    UNIQUE (event_id, email)
);
"""

SAMPLE_EVENTS = [
    ("Intro to Open Source", "FOSS Club", "Workshop", "2026-11-05",
     "Seminar Hall 2", "Learn how to find a project, fork it and make your first pull request.", 80),
    ("Git & GitHub Bootcamp", "IEEE Society", "Workshop", "2026-11-12",
     "Lab 4, Tech Park", "Hands-on session covering commits, branches and collaboration.", 60),
    ("Campus Hackathon 2026", "FOSS Club", "Hackathon", "2026-12-02",
     "Main Auditorium", "A 24-hour hackathon to build useful tools for campus life.", 120),
    ("Figma for Beginners", "IEEE Society", "Workshop", "2026-11-20",
     "Design Studio", "Wireframing and prototyping basics for first-year students.", 40),
    ("Tech Talk: Careers in Software", "IEEE Society", "Seminar", "2026-12-10",
     "Seminar Hall 1", "Alumni share how they started their software careers.", 150),
    ("Volunteer Orientation", "FOSS Club", "Volunteering", "2026-11-03",
     "Room 301", "Meet the team and pick a volunteering domain for the semester.", 50),
]


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    """Create tables and add sample events on first run."""
    with get_connection() as conn:
        conn.executescript(SCHEMA)
        count = conn.execute("SELECT COUNT(*) FROM events").fetchone()[0]
        if count == 0:
            conn.executemany(
                "INSERT INTO events (title, club, category, event_date, venue, description, capacity) "
                "VALUES (?, ?, ?, ?, ?, ?, ?)", SAMPLE_EVENTS)
