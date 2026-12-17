# TASKFLOW — Collaborative Project Management

A full-stack project management app built with Django, SQLite, HTML, CSS and JavaScript.

## Features
- User registration, login and logout
- Create projects and add team members by username
- Kanban task board: To Do, In Progress, Done
- Create tasks, assign members, set due dates and priorities
- Task comments and activity notifications
- Dashboard with project/task statistics
- Responsive Midnight Navy + Electric Violet UI

## Run on Windows
```powershell
cd TASKFLOW
py -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
py manage.py migrate
py manage.py runserver
```
Open http://127.0.0.1:8000/

Create an admin account (optional):
```powershell
py manage.py createsuperuser
```
Admin: http://127.0.0.1:8000/admin/

## Notes
SQLite database is created automatically as `db.sqlite3` after migration.
This version uses standard Django requests and notification polling-ready database records; WebSocket live updates are not enabled.
