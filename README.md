# Student Academic Records Portal

A web-based **Student Academic Records Interface** built as part of **Database Application Development** coursework. This project demonstrates the **Presentation Tier** of a three-tier web architecture using HTML5, CSS3, and vanilla JavaScript, structured for integration with a Python backend (Django / Flask / FastAPI) and relational database (PostgreSQL / SQLite).

---

## Features

- **Responsive Academic Portal UI:** Clean, card-based interface designed with HTML5 and CSS3.
- **Real-Time Client-Side Search:** Filter student records dynamically by Registration Number, Student Name, or CGPA.
- **Instant Reset & Status Feedback:** Interactive controls with live record count updates.
- **Three-Tier Architecture Ready:** Decoupled front-end structure prepared to consume RESTful JSON endpoints from a Python application tier.

---

## Project Structure

```text
school_portal/
├── index.html          # Presentation Tier interface (HTML, CSS, JavaScript)
├── manage.py           # Django project management utility
├── school_portal/      # Django project configuration (settings, URLs, WSGI/ASGI)
├── students/           # Django application module (models, views, migrations)
├── .gitignore          # Git ignore rules for Python, Django, and local files
└── README.md           # Project documentation