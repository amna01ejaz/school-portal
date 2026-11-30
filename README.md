# Student Academic Studio

An interactive **Student Academic Records & Analytics Dashboard** built for **Database Application Development**. Designed as a clean **Presentation Tier** interface in HTML5, CSS3, and vanilla JavaScript, structured so it can later connect to a Python **Application Tier** (Django, Flask, or FastAPI) and a relational **Database Tier** (PostgreSQL or SQLite).

---

## Key Features

- **Dual Color Themes:** Switch live between **Grape + Blue** and **Pink + Charcoal** palettes.
- **Live KPI Summary Cards:** Tracks total students, mean CGPA, honors scholars (`CGPA >= 3.70`), and top CGPA.
- **Program Enrollment Breakdown:** Shows student count, percentage share, and average CGPA across degree programs.
- **Search, Filter & Column Sorting:** Filter by name, registration ID, program, or standing, and sort columns ascending or descending.
- **Add, Edit & Delete Records:** Create or update student profiles via modal with validation and duplicate registration ID checks.
- **Persistent Browser Storage & CSV Export:** Saves changes in `localStorage` and exports filtered records to `students.csv`.

---

## Project Structure

```text
school_portal/
├── index.html          # Presentation Tier dashboard (HTML, CSS, JavaScript)
├── manage.py           # Django management script
├── school_portal/      # Django project settings and routing
├── students/           # Django app package (models, views, migrations)
├── .gitignore          # Ignored cache, environment, and local database files
└── README.md           # Project overview and usage guide