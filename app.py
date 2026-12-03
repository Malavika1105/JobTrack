from flask import Flask, render_template, request, redirect, Response
import sqlite3
import csv
from database import init_db
import io
from datetime import datetime
app = Flask(__name__)
init_db()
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


app = Flask(__name__)


# Display all applications

# Display, search and filter applications
# Dashboard, search and filter
@app.route('/')
def home():
    search = request.args.get('search', '').strip()
    status = request.args.get('status', '')

    conn = sqlite3.connect("jobs.db")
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
        params.extend(['%' + search + '%',
                       '%' + search + '%'])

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

    conn = sqlite3.connect("jobs.db")
    cursor = conn.cursor()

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
    conn = sqlite3.connect("jobs.db")
    cursor = conn.cursor()

    cursor.execute("DELETE FROM applications WHERE id = ?", (id,))

    conn.commit()
    conn.close()

    return redirect('/')
# Edit an application
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):

    conn = sqlite3.connect("jobs.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM applications WHERE id = ?", (id,)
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
    conn = sqlite3.connect("jobs.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM applications ORDER BY id DESC")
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


if __name__ == '__main__':
    app.run(debug=False)
