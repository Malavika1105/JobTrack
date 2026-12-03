import sqlite3


def init_db(db_path="jobs.db"):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company TEXT NOT NULL,
            position TEXT NOT NULL,
            date TEXT NOT NULL,
            status TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def seed_demo_data(db_path):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    sample_jobs = [
        ("Google", "Software Engineer", "2026-11-10", "Applied"),
        ("Microsoft", "Python Developer", "2026-11-12", "Interview"),
        ("Amazon", "Backend Developer", "2026-11-15", "Rejected"),
        ("Infosys", "Systems Engineer", "2026-11-18", "Selected"),
        ("TCS", "Software Developer", "2026-11-20", "Applied"),
        ("Wipro", "Project Engineer", "2026-11-22", "Interview"),
        ("IBM", "Data Analyst", "2026-11-25", "Applied"),
        ("Accenture", "Associate Engineer", "2026-11-28", "Selected")
    ]

    cursor.executemany("""
        INSERT INTO applications
        (company, position, date, status)
        VALUES (?, ?, ?, ?)
    """, sample_jobs)

    conn.commit()
    conn.close()


if __name__ == "__main__":
    init_db()
    print("Database initialized successfully!")
