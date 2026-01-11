# IssueHub

IssueHub is a lightweight issue tracking system inspired by tools like Jira/Linear.  
It supports projects, issues, comments, assignees, and role-based permissions.

This repository contains:
- **Backend**: Django + Django REST Framework (JWT auth)
- **Frontend**: Vue 3 + Vite + Pinia

---

## Tech Choices & Trade-offs

### Backend
- **Django + Django REST Framework**
  - Fast to build, mature ecosystem
  - Strong permission & auth model
- **JWT (SimpleJWT)**
  - Stateless authentication
  - Easy frontend integration
- **PostgreSQL (dev/prod)**, **SQLite (tests)**
  - Postgres for real usage
  - SQLite for fast, frictionless testing
- **Custom User Model**
  - Email-based login
  - Explicit control over user fields

**Trade-offs**
- DRF ViewSets chosen for speed → less explicit than function-based views
- Nested routes implemented manually (comments, project issues)

---

### Frontend
- **Vue 3 + Composition API**
  - Modern, simple reactivity model
- **Vite**
  - Fast dev server and builds
- **Pinia**
  - Clean global state management
- **Axios**
  - Simple HTTP client

**Trade-offs**
- Inline styles used instead of Tailwind (faster iteration, less config)
- No component library (keeps bundle small, faster MVP)

---

## Setup Instructions

### Prerequisites
- Python **3.11+**
- Node.js **18+**
- PostgreSQL (optional for local dev; SQLite used for tests)

---

## Backend Setup

### 1. Create virtual environment

cd IssueHub-be
python -m venv venv
source venv/bin/activate   # macOS / Linux
# venv\Scripts\activate    # Windows


### 2. Install dependencies

pip install -r requirements.txt


### 3. Environment variables

Create a `.env` file in `IssueHub-be/` (or export these manually):

DB_NAME=issuehub
DB_USER=your_db_user
DB_PASSWORD=
DB_HOST=localhost
DB_PORT=5432

Tests use SQLite automatically.


### 4. Run database migrations

python manage.py migrate


### 5. (Optional) Seed demo data

Creates demo users, projects, issues, and comments.

python manage.py seed

Demo credentials:
email: user1@demo.com
password: password123


### 6. Run backend server

python manage.py runserver

Backend runs at:
http://localhost:8000


## Frontend Setup

### 1. Install dependencies

cd IssueHub-fe/issuehub-frontend
npm install


### 2. Run frontend dev server

npm run dev

Frontend runs at:
http://localhost:5173


## Running Tests

### Backend tests

Uses Django TestCase and DRF APITestCase.
SQLite (in-memory) is used automatically for tests.

cd IssueHub-be
python manage.py test core

Covers:
- Auth (signup, login, me)
- Projects & membership
- Issues (create, update, delete)
- Comments & permissions


### Frontend tests

Not implemented yet.
Planned: Vitest (unit) and Playwright/Cypress (E2E).


## Common Commands (Quick Reference)

Backend:
source venv/bin/activate
python manage.py runserver
python manage.py test core
python manage.py seed

Frontend:
npm install
npm run dev

## Known Limitations & What I’d Do With More Time

### Known Limitations

- No soft delete for issues or comments (hard deletes only)
- No pagination on large lists (projects, issues, comments)
- No file attachments on issues or comments
- No notifications (email or in-app)
- Minimal frontend role-based UI hiding (backend is the source of truth)
- No frontend test coverage yet
- No real-time updates (requires refresh)
- No rate limiting or API throttling
- No Docker or production deployment configuration
- No logs or activity history

---

### What I’d Do With More Time

#### Backend Improvements
- Implement soft deletes with audit logs
- Add pagination and advanced filtering using DRF filters
- Introduce background tasks (Celery + Redis) for notifications
- Add WebSocket support for real-time issue updates
- Improve validation and error consistency across APIs
- Add rate limiting and request throttling
- Introduce role management APIs (change/remove members)

#### Frontend Improvements
- Hide maintainer-only actions in the UI
- Add better loading, empty, and error states
- Implement frontend unit tests (Vitest)
- Add end-to-end tests (Playwright or Cypress)
- Improve accessibility and keyboard navigation

#### DevOps & Quality
- Add Docker and docker-compose for local dev
- Add CI with GitHub Actions
- Add automated linting and formatting
- Environment-specific settings (dev / staging / prod)


