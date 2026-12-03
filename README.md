# 💼 JobTrack – Job Application Tracker

JobTrack is a full-stack web application designed to help students,
job seekers and professionals organize, manage and track their job
applications efficiently.

The application provides an interactive dashboard, application
management, search and filtering, visual analytics and CSV export
functionality through a responsive dark-themed interface.

## 🚀 Live Demo

🔗 **[Launch JobTrack](https://jobtrack-sz4d.onrender.com/)**

Explore the application without registration or login.

Each visitor receives a separate temporary database containing
eight sample job applications. Visitors can add, edit, delete,
search and export applications without affecting other visitors'
records.

> **Note:** JobTrack is hosted on Render's free tier.
> The initial loading may take up to a minute due to cold starts.
> Demo records are temporary. Please use fictional data.

---

## ✨ Features

### Application Management

- Add new job applications.
- Edit existing application details.
- Delete applications with confirmation.
- Track company name, job position and application date.
- Manage application statuses:
  - Applied
  - Interview
  - Selected
  - Rejected

### Interactive Dashboard

- Total application count.
- Applied application count.
- Interview count.
- Selected application count.
- Rejected application count.
- Automatic selection rate calculation.
- Dynamic doughnut chart using Chart.js.

### Search and Filtering

- Search applications by company name.
- Search applications by job position.
- Filter applications by status.
- Reset search and filter options.

### CSV Export

- Download application records as a CSV file.
- Open exported records in Excel or Google Sheets.
- Basic CSV formula injection protection.

### User Interface

- Modern dark-themed dashboard.
- Responsive layout using Bootstrap 5.
- Bootstrap Icons integration.
- Color-coded application status badges.
- Mobile-friendly design.

### Security and Demo Mode

- Server-side input validation.
- Parameterized SQL queries.
- CSRF protection using Flask-WTF.
- Secure session cookie configuration for deployment.
- Separate temporary databases for demo visitors.
- Maximum of 50 applications per demo visitor.
- Inactive demo database expiry after 24 hours.
- Request body size limited to 16 KB.
- Environment variable-based secret key configuration.

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|------------|
| Frontend | HTML5, CSS3, Bootstrap 5 |
| Backend | Python, Flask |
| Database | SQLite |
| Template Engine | Jinja2 |
| Data Visualization | Chart.js |
| Icons | Bootstrap Icons |
| Security | Flask-WTF, CSRF Protection |
| Production Server | Gunicorn |
| Cloud Hosting | Render |
| Version Control | Git, GitHub |
| Development Environment | Visual Studio Code |

---

## 📸 Screenshots

### Dashboard

![Dashboard](screenshots/dashboard.png)

### Application Analytics

![Analytics](screenshots/analytics.png)

### Application Management

![Application List](screenshots/applications.png)

### Edit Application

![Edit Application](screenshots/edit.png)

---

## 📁 Project Structure

```text
JobTrack/
│
├── app.py
├── database.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── templates/
│   ├── index.html
│   └── edit.html
│
├── static/
│   └── style.css
│
└── screenshots/
    ├── dashboard.png
    ├── analytics.png
    ├── applications.png
    └── edit.png
```

### File Description

| File | Description |
|------|-------------|
| app.py | Flask application, routes and backend logic |
| database.py | Database initialization and demo data generation |
| index.html | Dashboard and application management interface |
| edit.html | Edit application interface |
| style.css | Custom styling and dark theme |
| requirements.txt | Python dependencies |
| .gitignore | Excludes local and sensitive files from Git |
| screenshots/ | Application screenshots |

---

## ⚙️ Installation and Setup

Follow the steps below to run JobTrack locally.

### 1. Clone the Repository

```bash
git clone https://github.com/Malavika1105/JobTrack.git
```

### 2. Navigate to the Project Directory

```bash
cd JobTrack
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
source venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Initialize the Database

```bash
python database.py
```

The SQLite database is also initialized automatically
when the application starts in local mode.

### 7. Run the Application

```bash
python app.py
```

### 8. Open the Application

Visit the following URL in your browser:

```text
http://127.0.0.1:5000
```

---

## 🗄️ Database Design

JobTrack uses SQLite to store application records.

### Applications Table

| Field | Data Type | Description |
|-------|-----------|-------------|
| id | INTEGER | Primary key, auto-increment |
| company | TEXT | Company name |
| position | TEXT | Job position |
| date | TEXT | Application date |
| status | TEXT | Current application status |

The application performs CRUD operations:

- **Create:** Add a new job application.
- **Read:** Display and search existing applications.
- **Update:** Modify application details.
- **Delete:** Remove an application.

---

## 🔄 Application Workflow

```mermaid
flowchart TD
    A[User] --> B[Web Interface]
    B --> C[Flask Backend]
    C --> D[Input Validation and CSRF Protection]
    D --> E[SQLite Database]
    E --> C
    C --> F[Dashboard and Analytics]
    F --> B
    C --> G[CSV Export]
```

---

## 🔗 Application Routes

| Route | HTTP Method | Description |
|-------|-------------|-------------|
| / | GET | Dashboard, search and filtering |
| /add | POST | Add a new application |
| /edit/id | GET | Display edit form |
| /edit/id | POST | Update application |
| /delete/id | POST | Delete application |
| /export | GET | Download CSV file |

---

## 📊 Dashboard Analytics

The dashboard automatically calculates and displays
application statistics based on the stored records.

### Selection Rate

Selection Rate = (Selected Applications / Total Applications) × 100

If there are no applications, the selection rate is displayed as 0%.

Chart.js is used to visualize the distribution of
application statuses through a doughnut chart.

---

## 🔒 Security Features

### Input Validation

Application details are validated on the server before
being inserted or updated in the database.

Validation includes:

- Required field checking.
- Maximum input length checking.
- Application date validation.
- Application status validation.

### SQL Injection Protection

Parameterized SQL queries are used to prevent user input
from being directly inserted into SQL statements.

### CSRF Protection

Flask-WTF is used to protect POST forms against
Cross-Site Request Forgery (CSRF).

### Session-Based Visitor Isolation

In public demo mode, each visitor receives a unique
session identifier associated with a separate temporary
SQLite database.

This allows visitors to explore the application without
modifying other visitors' records.

### Demo Storage Management

The application implements:

- A maximum of 50 applications per visitor.
- A maximum of 100 demo databases.
- Cleanup of databases inactive for more than 24 hours
  when the demo is accessed.
- Temporary database storage.
- A maximum request body size of 16 KB.

The demo is intended for fictional data and is not
designed for storing sensitive personal information.

---

## ☁️ Deployment

JobTrack is deployed on Render using Gunicorn
as the production WSGI server.

### Build Command

```bash
pip install -r requirements.txt
```

### Start Command

```bash
gunicorn --workers 1 --threads 1 --bind 0.0.0.0:$PORT app:app
```

A single worker and thread are used to avoid concurrent
demo database creation and cleanup conflicts.

### Environment Variables

| Variable | Description |
|----------|-------------|
| DEMO_MODE | Set to true to enable public demo mode |
| SECRET_KEY | Secret key used for session and CSRF security |

The secret key is configured through Render's environment
variables and is not included in the source code.

---

## 🧪 Testing

The following functionality has been tested locally:

- Adding applications.
- Editing applications.
- Deleting applications.
- Searching applications.
- Filtering by status.
- Dashboard statistics.
- Chart visualization.
- CSV export.
- Form submission with CSRF protection.
- Demo visitor data isolation.

Storage limits, expiry cleanup and comprehensive security
testing remain areas for further verification.

---

## 📌 Limitations

- Demo records are temporary.
- Free hosting may experience cold starts.
- Demo data may reset after server restarts or redeployment.
- Permanent user registration and authentication are
  not currently implemented.
- The application is designed as a portfolio project
  rather than a production-grade recruitment platform.

---

## 🔮 Future Enhancements

- User registration and authentication.
- Permanent user-specific application storage.
- Interview reminders and notifications.
- Application deadline tracking.
- Resume and cover letter attachments.
- Advanced career analytics.
- Pagination and sorting.
- Integration with job search platforms.
- Migration to PostgreSQL for persistent cloud storage.

---

## 🎯 Learning Outcomes

This project provided practical experience in:

- Full-stack web application development.
- Python and Flask backend development.
- REST-style application routing.
- Database design and CRUD operations.
- SQL query execution.
- Frontend development using Bootstrap.
- Data visualization using Chart.js.
- Form validation and web application security.
- Session management.
- Git and GitHub version control.
- Cloud deployment using Render and Gunicorn.

---

## 👩‍💻 Author

**Malavika Sunooj**

B.Tech Computer Science and Engineering

College of Engineering Trikaripur

APJ Abdul Kalam Technological University (KTU)

GitHub: [Malavika1105](https://github.com/Malavika1105)

---

## ⭐ Support

If you find this project useful, consider giving
the repository a star.

---

**JobTrack – Your career journey, simplified.**
