# JobTrack – Job Application Tracker

A full-stack web application designed to help job seekers
organize, monitor and manage their job applications through
a centralized dashboard.

## Features

- Add, view, edit and delete job applications.
- Search applications by company name or job position.
- Filter applications by status.
- Dynamic dashboard with application statistics.
- Interactive doughnut chart for status distribution.
- Automatic selection rate calculation.
- Export application records as CSV.
- Modern dark-themed responsive interface.
- Server-side input validation.
- Persistent data storage using SQLite.
## Screenshots

### Dashboard
![Dashboard](screenshots/dashboard.png)

### Application Analytics
![Analytics](screenshots/analytics.png)

### Application Management
![Applications](screenshots/applications.png)

## Technology Stack

| Technology | Purpose |
|------------|---------|
| Python | Backend programming |
| Flask | Web framework |
| SQLite | Database |
| HTML5 | Page structure |
| CSS3 | Custom styling |
| Bootstrap 5 | Responsive interface |
| JavaScript | Client-side functionality |
| Chart.js | Data visualization |
| Jinja2 | Dynamic HTML templates |

## Project Structure

```text
JobTracker/
├── app.py
├── database.py
├── requirements.txt
├── .gitignore
├── README.md
├── static/
│   └── style.css
└── templates/
    ├── index.html
    └── edit.html
```

## Installation and Setup

### 1. Clone the repository

Clone this repository using Git and open the project folder.

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Initialize the database

```bash
python database.py
```

### 6. Run the application

```bash
python app.py
```

Open http://127.0.0.1:5000 in your browser.

## Application Workflow

1. Enter company name, job position, date and status.
2. Store application details in the SQLite database.
3. View and manage applications through the dashboard.
4. Monitor application progress using analytics.
5. Export application records in CSV format.

## Security Features

- Parameterized SQL queries.
- Server-side input validation.
- Application status and date validation.
- Input length restrictions.
- Delete confirmation.

## Future Enhancements

- User authentication and individual accounts.
- Interview reminders.
- Application deadline tracking.
- Resume management.
- Cloud database integration.

## Project Status

Local application development and functionality testing
completed.

This project is currently intended for local use and
educational demonstration.

## Author

Malavika Sunooj

B.Tech Computer Science and Engineering
