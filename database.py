
import sqlite3

DB_NAME = "volmate.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS members (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            branch TEXT,
            skills TEXT,
            interests TEXT,
            experience TEXT,
            availability TEXT,
            preferred_roles TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            event_name TEXT NOT NULL,
            description TEXT,
            event_date TEXT,
            event_time TEXT,
            required_roles TEXT
        )
    """)

    conn.commit()
    conn.close()


def add_member(name, branch, skills, interests,
               experience, availability, preferred_roles):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO members
        (name, branch, skills, interests, experience,
         availability, preferred_roles)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (name, branch, skills, interests, experience,
          availability, preferred_roles))

    conn.commit()
    conn.close()


def get_members():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM members")
    members = cursor.fetchall()

    conn.close()
    return members


def add_event(event_name, description, event_date,
              event_time, required_roles):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO events
        (event_name, description, event_date,
         event_time, required_roles)
        VALUES (?, ?, ?, ?, ?)
    """, (event_name, description, event_date,
          event_time, required_roles))

    conn.commit()
    conn.close()


def get_events():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM events")
    events = cursor.fetchall()

    conn.close()
    return events
