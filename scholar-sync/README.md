# Scholar Sync

A lightweight academic task manager built with Python (Flask), HTML, CSS and JavaScript.

## Run on Windows
1. Install Python 3.11+ from https://www.python.org/downloads/
2. During setup, tick **Add Python to PATH**.
3. Extract this ZIP.
4. Double-click `run_windows.bat`.
5. Open http://127.0.0.1:5000 in your browser.

## Features
- Student signup and login
- Per-user academic task storage in JSON
- Add, complete and delete tasks
- Subject, deadline and priority fields
- Overdue and next-three-day deadline alerts
- Progress summary and task search/filter

## Project structure
- `app.py`: Flask routes and application entry point
- `auth.py`: registration and authentication
- `tasks.py`: task storage and operations
- `utils.py`: progress calculations and deadline alerts
- `templates/`: page templates
- `static/`: CSS and JavaScript
- `data/`: JSON data files (created as needed)

## Notes
This implementation is reconstructed from the supplied project report; the original source code was not included. The report's three-attempt login limit is not implemented in this version. For a production deployment, replace the development Flask secret key and use a stronger password-hashing scheme such as Werkzeug's password hash utilities.
