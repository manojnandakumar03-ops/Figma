# Event Registration Web Application (Django)

A beginner-friendly Django project for event registration.

## Features
- Home page showing available events
- Event details and registration form
- Saves registrations in SQLite
- Confirmation page after registration
- Django admin to manage events and registrations

## Setup (Windows / VS Code)

1. Extract the ZIP folder.
2. Open the extracted folder in VS Code.
3. Open Terminal and run:

```bash
python -m venv venv
venv\\Scripts\\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

4. Open http://127.0.0.1:8000/ in your browser.
5. Admin page: http://127.0.0.1:8000/admin/

## Add sample events
Log in to the admin page and add events with a title, description, date, time, venue, and available seats.

## Notes
- The database file (`db.sqlite3`) is created automatically after migration.
- This is a local development project. Before public deployment, configure production settings, a production database, static-file hosting, and security settings.
