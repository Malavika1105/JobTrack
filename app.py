from flask import Flask, render_template, request, redirect, Response, session
from flask_wtf.csrf import CSRFProtect
from database import init_db, seed_demo_data
from datetime import datetime
import time
from flask import abort

import sqlite3
import csv
import io
import tempfile
import os
import uuid
import re


# Initialize Flask application
app = Flask(__name__)


# Application configuration
DEMO_MODE = os.environ.get("DEMO_MODE") == "true"


app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY")

if not DEMO_MODE and not app.config["SECRET_KEY"]:
    app.config["SECRET_KEY"] = os.urandom(32)

app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
app.config["SESSION_COOKIE_SECURE"] = (
    DEMO_MODE and os.environ.get("LOCAL_DEMO_TEST") != "true"
)
# Limit incoming request size to 16 KB
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024

# Demo storage limits
MAX_DEMO_APPLICATIONS = 50
MAX_DEMO_VISITORS = 100
DEMO_EXPIRY_SECONDS = 24 * 60 * 60

if DEMO_MODE and not app.config["SECRET_KEY"]:
    raise RuntimeError("SECRET_KEY is required in demo mode")

if not DEMO_MODE:
    init_db()


# Enable CSRF protection
csrf = CSRFProtect(app)


# Temporary demo database directory
DEMO_DIR = os.path.join(tempfile.gettempdir(), "jobtrack_demo")

# Remove expired demo databases
def cleanup_demo_databases():

    os.makedirs(DEMO_DIR, exist_ok=True)

    current_time = time.time()

    for filename in os.listdir(DEMO_DIR):

        if not re.fullmatch(r"[a-f0-9]{32}\.db", filename):
            continue

        db_path = os.path.join(DEMO_DIR, filename)

        try:
            last_used = os.path.getmtime(db_path)

            if current_time - last_used > DEMO_EXPIRY_SECONDS:
                os.remove(db_path)

        except FileNotFoundError:
            continue
# Validate application details
def validate_application(company, position, date, status):

    valid_statuses = [
        'Applied', 'Interview', 'Selected', 'Rejected'
    ]

    if not company or not position or not date:
        return "All fields are required"

    if len(company) > 100 or len(position) > 100:
        return "Input is too long"

    if status not in valid_statuses:
        return "Invalid application status"

    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        return "Invalid application date"

    return None


# Database connection
# Database connection
def get_db_connection():

    if not DEMO_MODE:
        return sqlite3.connect("jobs.db")

    cleanup_demo_databases()

    visitor_id = session.get("visitor_id")

    if not visitor_id or not re.fullmatch(r"[a-f0-9]{32}", visitor_id):
        visitor_id = uuid.uuid4().hex
        session["visitor_id"] = visitor_id

    db_path = os.path.join(DEMO_DIR, visitor_id + ".db")

    if not os.path.exists(db_path):

        databases = [
            filename for filename in os.listdir(DEMO_DIR)
            if re.fullmatch(r"[a-f0-9]{32}\.db", filename)
        ]

        if len(databases) >= MAX_DEMO_VISITORS:
            abort(503, description="Demo is busy. Please try again later.")

        temp_path = db_path + ".tmp"

        try:
            init_db(temp_path)
            seed_demo_data(temp_path)
            os.replace(temp_path, db_path)

        finally:
            if os.path.exists(temp_path):
                os.remove(temp_path)

    # Update last-used time
    os.utime(db_path, None)

    return sqlite3.connect(db_path)
# Dashboard, search and filter
@app.route('/')
def home():

    search = request.args.get('search', '').strip()
    status = request.args.get('status', '')

    conn = get_db_connection()
    cursor = conn.cursor()

    # Dashboard statistics
    cursor.execute("SELECT COUNT(*) FROM applications")
    total = cursor.fetchone()[0]

    cursor.execute("""
        SELECT status, COUNT(*)
        FROM applications
        GROUP BY status
    """)

    counts = dict(cursor.fetchall())

    applied = counts.get('Applied', 0)
    interview = counts.get('Interview', 0)
    selected = counts.get('Selected', 0)
    rejected = counts.get('Rejected', 0)

    selection_rate = round(selected / total * 100, 1) if total else 0

    # Search and filter
    query = "SELECT * FROM applications WHERE 1=1"
    params = []

    if search:
        query += " AND (company LIKE ? OR position LIKE ?)"
        params.extend([
            '%' + search + '%',
            '%' + search + '%'
        ])

    if status:
        query += " AND status = ?"
        params.append(status)

    query += " ORDER BY id DESC"

    cursor.execute(query, params)
    applications = cursor.fetchall()

    conn.close()

    return render_template(
        "index.html",
        applications=applications,
        search=search,
        status=status,
        total=total,
        applied=applied,
        interview=interview,
        selected=selected,
        rejected=rejected,
        selection_rate=selection_rate
    )


# Add a new application
# Add a new application
@app.route('/add', methods=['POST'])
def add():

    company = request.form.get('company', '').strip()
    position = request.form.get('position', '').strip()
    date = request.form.get('date', '').strip()
    status = request.form.get('status', '')

    error = validate_application(
        company, position, date, status
    )

    if error:
        return error, 400

    conn = get_db_connection()
    cursor = conn.cursor()

    # Limit applications in demo mode
    if DEMO_MODE:

        cursor.execute("BEGIN IMMEDIATE")

        cursor.execute("SELECT COUNT(*) FROM applications")
        total = cursor.fetchone()[0]

        if total >= MAX_DEMO_APPLICATIONS:
            conn.rollback()
            conn.close()

            return "Demo limit reached. Delete an application to add another.", 400

    cursor.execute("""
        INSERT INTO applications
        (company, position, date, status)
        VALUES (?, ?, ?, ?)
    """, (company, position, date, status))

    conn.commit()
    conn.close()

    return redirect('/')


# Delete an application
@app.route('/delete/<int:id>', methods=['POST'])
def delete(id):

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM applications WHERE id = ?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect('/')


# Edit an application
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM applications WHERE id = ?",
        (id,)
    )

    job = cursor.fetchone()

    if job is None:
        conn.close()
        return "Application not found", 404

    if request.method == 'POST':

        company = request.form.get('company', '').strip()
        position = request.form.get('position', '').strip()
        date = request.form.get('date', '').strip()
        status = request.form.get('status', '')

        error = validate_application(
            company, position, date, status
        )

        if error:
            conn.close()
            return error, 400

        cursor.execute("""
            UPDATE applications
            SET company = ?, position = ?,
                date = ?, status = ?
            WHERE id = ?
        """, (company, position, date, status, id))

        conn.commit()
        conn.close()

        return redirect('/')

    conn.close()

    return render_template("edit.html", job=job)


# Export applications as CSV
@app.route('/export')
def export():

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM applications ORDER BY id DESC"
    )

    applications = cursor.fetchall()

    conn.close()

    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow([
        'ID', 'Company', 'Position', 'Date', 'Status'
    ])

    for job in applications:

        safe_job = [
            "'" + value if isinstance(value, str)
            and value.lstrip().startswith(('=', '+', '-', '@'))
            else value
            for value in job
        ]

        writer.writerow(safe_job)

    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={
            "Content-Disposition":
            "attachment; filename=job_applications.csv"
        }
    )


# Run application
if __name__ == '__main__':
    app.run(debug=False)
