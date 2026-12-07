
import sqlite3

DATABASE = "eventworth.db"


def get_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def initialize_database():
    conn = get_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            event_type TEXT,
            professions TEXT,
            interests TEXT,
            skills TEXT,
            experience_level TEXT,
            mode TEXT,
            cost REAL,
            description TEXT
        )
    """)

    count = conn.execute(
        "SELECT COUNT(*) FROM events"
    ).fetchone()[0]

    if count == 0:
        sample_events = [
            (
                "AI Innovation Hackathon",
                "Hackathon",
                "Student,Developer",
                "AI,Machine Learning,Innovation",
                "Python,ML,Problem Solving",
                "Beginner",
                "Online",
                0,
                "Build innovative AI solutions."
            ),
            (
                "Python Development Workshop",
                "Workshop",
                "Student,Developer",
                "Programming,Python,Development",
                "Python,Problem Solving",
                "Beginner",
                "Offline",
                200,
                "Learn Python through practical exercises."
            ),
            (
                "Data Science Webinar",
                "Webinar",
                "Student,Analyst,Developer",
                "Data Science,AI,Analytics",
                "Python,Statistics,Data Analysis",
                "Intermediate",
                "Online",
                0,
                "Explore data science concepts."
            ),
            (
                "Startup Networking Conference",
                "Conference",
                "Entrepreneur,Student",
                "Business,Networking,Startups",
                "Communication,Leadership",
                "Intermediate",
                "Offline",
                500,
                "Connect with founders and professionals."
            ),
            (
                "Web Development Internship",
                "Internship",
                "Student,Developer",
                "Web Development,Programming",
                "HTML,CSS,JavaScript,Python",
                "Beginner",
                "Online",
                0,
                "Gain practical development experience."
            ),
            (
                "Advanced Machine Learning Seminar",
                "Seminar",
                "Student,Developer,Researcher",
                "AI,Machine Learning,Research",
                "Python,ML,Deep Learning",
                "Advanced",
                "Online",
                300,
                "Explore advanced machine learning."
            )
        ]

        conn.executemany("""
            INSERT INTO events (
                title, event_type, professions, interests,
                skills, experience_level, mode, cost, description
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, sample_events)

    conn.commit()
    conn.close()


def get_all_events():
    conn = get_connection()

    events = conn.execute(
        "SELECT * FROM events"
    ).fetchall()

    conn.close()
    return events


def add_event(data):
    conn = get_connection()

    conn.execute("""
        INSERT INTO events (
            title, event_type, professions, interests,
            skills, experience_level, mode, cost, description
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        data["title"],
        data["event_type"],
        data["professions"],
        data["interests"],
        data["skills"],
        data["experience_level"],
        data["mode"],
        data["cost"],
        data["description"]
    ))

    conn.commit()
    conn.close()
