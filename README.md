# Flask Portfolio Website

A complete personal portfolio website built with Flask and Python 3. The application is structured to demonstrate backend engineering skills, not just frontend presentation.

It includes:

- Flask app factory and Blueprints
- Jinja2 templates in `app/templates/`
- Static assets in `app/static/`
- SQLite database via SQLAlchemy
- Contact form handling with backend persistence
- JSON API endpoint at `/api/projects`
- Friendly 404 and 500 pages
- Docker support for containerized deployment

## Tech Choices

- `Flask`: lightweight, clear routing and templating, ideal for showing backend fundamentals
- `Flask-SQLAlchemy`: simple ORM layer for projects and contact submissions
- `SQLite`: zero-setup local database that is easy to run and demo
- `Bootstrap 5`: fast responsive styling without adding frontend build tooling
- `Gunicorn`: production WSGI server for Docker and cloud deployment

## Project Structure

```text
Portfolio/
├── app.py
├── config.py
├── requirements.txt
├── Dockerfile
├── database/
│   └── schema.sql
├── instance/
├── app/
│   ├── __init__.py
│   ├── extensions.py
│   ├── models.py
│   ├── seed.py
│   ├── blueprints/
│   │   ├── api/
│   │   │   ├── __init__.py
│   │   │   └── routes.py
│   │   └── main/
│   │       ├── __init__.py
│   │       └── routes.py
│   ├── static/
│   │   ├── css/
│   │   │   └── styles.css
│   │   ├── images/
│   │   │   └── profile-photo.svg
│   │   └── js/
│   │       └── main.js
│   └── templates/
│       ├── base.html
│       ├── index.html
│       ├── about.html
│       ├── skills.html
│       ├── projects.html
│       ├── contact.html
│       └── errors/
│           ├── 404.html
│           └── 500.html
```

## Installation

### 1. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
python -m venv .venv
source .venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

## Environment Setup

The app runs with sensible defaults. Optional environment variables:

```bash
SECRET_KEY=change-this-in-production
DATABASE_URL=sqlite:///instance/portfolio.db
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=465
SMTP_USERNAME=yourgmail@gmail.com
SMTP_PASSWORD=your-gmail-app-password
CONTACT_TO_EMAIL=yourgmail@gmail.com
CONTACT_SENDER_NAME=Hafzan Portfolio
```

Notes:

- If `DATABASE_URL` is not set, the app uses SQLite at `instance/portfolio.db`
- PostgreSQL can be used by setting `DATABASE_URL` to a PostgreSQL connection string
- Gmail SMTP requires 2-Step Verification and an App Password, not your normal Gmail password

### Gmail SMTP setup

1. Enable 2-Step Verification on your Gmail account.
2. Generate a Gmail App Password.
3. Set these environment variables before running the app.

Windows PowerShell:

```powershell
$env:SMTP_SERVER="smtp.gmail.com"
$env:SMTP_PORT="465"
$env:SMTP_USERNAME="yourgmail@gmail.com"
$env:SMTP_PASSWORD="your-16-char-app-password"
$env:CONTACT_TO_EMAIL="yourgmail@gmail.com"
$env:CONTACT_SENDER_NAME="Hafzan Portfolio"
```

After setting them, start the app in the same terminal:

```powershell
python app.py
```

## Run Locally

### Option 1: direct Python run

```bash
python app.py
```

### Option 2: Flask CLI

Windows PowerShell:

```powershell
$env:FLASK_APP="app.py"
$env:FLASK_ENV="development"
flask run
```

macOS / Linux:

```bash
export FLASK_APP=app.py
export FLASK_ENV=development
flask run
```

The app will be available at:

```text
http://127.0.0.1:5000
```

## Database Behavior

- Tables are created automatically on first run
- Project data is seeded automatically if the database is empty
- Contact submissions are stored in the `contact_submission` table
- The SQL schema is also included in `database/schema.sql`

## API

This portfolio exposes a REST endpoint:

```text
GET /api/projects
```

Example response:

```json
{
  "count": 4,
  "projects": [
    {
      "id": 1,
      "title": "Home Service Booking System",
      "short_description": "A full-stack MERN platform for booking, provider management, payments, and role-based access.",
      "tech_stack": ["MongoDB", "Express.js", "React.js", "Node.js"],
      "github_url": null,
      "live_url": null
    }
  ]
}
```

## Contact Form

The `/contact` page demonstrates:

- server-side validation
- flash messages
- form re-rendering on validation failure
- database persistence
- backend logging of submissions
- SMTP delivery to Gmail when configured

If Gmail SMTP is not configured, the message is still saved to the database and the UI shows a warning instead of silently failing.

## Docker

### Build the image

```bash
docker build -t hafzan-portfolio .
```

### Run the container

```bash
docker run -p 5000:5000 hafzan-portfolio
```

Then open:

```text
http://127.0.0.1:5000
```

## Deployment

### Render

1. Push the repository to GitHub.
2. Create a new Web Service on Render.
3. Use:

```text
Build Command: pip install -r requirements.txt
Start Command: gunicorn --bind 0.0.0.0:$PORT app:app
```

4. Set environment variables:

```text
SECRET_KEY=your-production-secret
DATABASE_URL=your-database-url
```

### Railway

1. Connect the GitHub repo to Railway.
2. Railway will detect the Dockerfile or Python app.
3. Set:

```text
SECRET_KEY=your-production-secret
DATABASE_URL=your-production-database-url
```

### Heroku

1. Create a Heroku app.
2. Add config vars:

```text
SECRET_KEY=your-production-secret
DATABASE_URL=your-production-database-url
```

3. Deploy using Git or GitHub integration.

### Vercel

This repository can be deployed to Vercel as a Python Flask app. The repo already includes [`vercel.json`](/C:/Users/Hafzan/OneDrive/Desktop/Portfolio/vercel.json) and [`api/index.py`](/C:/Users/Hafzan/OneDrive/Desktop/Portfolio/api/index.py) for routing all requests into the Flask application.

1. Push the repository to GitHub.
2. In Vercel, choose **Add New Project** and import `HafzanAhamed/my-portfolio`.
3. Leave the framework as auto-detected and deploy.
4. Set these environment variables in the Vercel project settings before promoting to production:

```text
SECRET_KEY=your-production-secret
DATABASE_URL=your-postgres-connection-string
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=465
SMTP_USERNAME=yourgmail@gmail.com
SMTP_PASSWORD=your-gmail-app-password
CONTACT_TO_EMAIL=yourgmail@gmail.com
CONTACT_SENDER_NAME=Hafzan Portfolio
ADMIN_USERNAME=admin
ADMIN_PASSWORD=choose-a-strong-password
```

Notes:

- If you do not set `DATABASE_URL`, the app falls back to `/tmp/portfolio.db` on Vercel. That works for previewing the site, but project edits, admin changes, and contact submissions will not persist across function restarts.
- For production, use a managed PostgreSQL database such as Vercel Postgres, Neon, Supabase, or any other hosted PostgreSQL provider.
- The Flask app is served through a single Python function, so all page routes and `/api/projects` continue to work through the same deployment.
- Static files remain inside the Flask app, which is acceptable for this project, though a future optimization would be moving public assets to `public/` for CDN delivery.

## Architecture Notes

- `app.py` is the entry point
- `app/__init__.py` creates the Flask app and registers Blueprints
- `app/blueprints/main/` handles page routes
- `app/blueprints/api/` handles JSON endpoints
- `app/models.py` contains ORM models
- `app/seed.py` centralizes portfolio content and project seed data
- `app/templates/` holds Jinja2 templates
- `app/static/` holds CSS, images, and JavaScript

## Customization

To update portfolio details:

- edit profile content in `app/seed.py`
- replace `app/static/images/profile-photo.svg` with a real photo if needed
- add new projects to `PROJECT_SEED` in `app/seed.py`

## Production Notes

- Replace the default `SECRET_KEY`
- Prefer PostgreSQL in production
- Run behind Gunicorn or another WSGI server
- Add CSRF protection and SMTP integration if you want a more production-complete contact workflow
