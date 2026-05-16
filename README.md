# Task Manager API

A secure REST API built with Flask, featuring JWT authentication and rate limiting.

## Features

- JWT authentication (register, login, protected routes)
- Full CRUD for tasks (create, read, update, delete)
- Priority levels: low, medium, high
- Filter tasks by priority and completion status
- Rate limiting to prevent brute force attacks
- SQLite database with SQLAlchemy ORM

## Tech Stack

- **Python** + **Flask**
- **Flask-JWT-Extended** — token authentication
- **Flask-SQLAlchemy** — database ORM
- **Flask-Limiter** — rate limiting
- **SQLite** — database

## Installation

```bash
git clone https://github.com/Juanes5567/task-manager-api.git
cd task-manager-api
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
python run.py
```

## API Endpoints

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| POST | /auth/register | Register a new user | No |
| POST | /auth/login | Login and get JWT token | No |
| GET | /auth/me | Get current user info | Yes |
| GET | /tasks/ | Get all tasks | Yes |
| POST | /tasks/ | Create a task | Yes |
| GET | /tasks/:id | Get a task by ID | Yes |
| PUT | /tasks/:id | Update a task | Yes |
| DELETE | /tasks/:id | Delete a task | Yes |

## Usage Example

```bash
# Register
curl -X POST http://127.0.0.1:5000/auth/register \
  -H "Content-Type: application/json" \
  -d '{"username": "juan", "email": "juan@example.com", "password": "123456"}'

# Login
curl -X POST http://127.0.0.1:5000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username": "juan", "password": "123456"}'

# Create task (use token from login)
curl -X POST http://127.0.0.1:5000/tasks/ \
  -H "Authorization: Bearer <your_token>" \
  -H "Content-Type: application/json" \
  -d '{"title": "My task", "priority": "high"}'
```