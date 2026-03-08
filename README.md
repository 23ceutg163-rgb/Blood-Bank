# Blood Bank (Django) — demo1

A simple Blood Bank Management web app built with **Django**.

## Features (UI)
- Donor, recipient, and staff dashboards
- Blood inventory and blood donation pages
- Blood request creation and request status update pages
- Appointment booking flow

(These screens live under `templates_c/`.)

## Tech
- Python + Django
- SQLite (development)

## Run locally

### 1) Clone the repo
```bash
git clone https://github.com/23ceutg163-rgb/Blood-Bank.git
cd Blood-Bank
```

### 2) Create & activate a virtual environment (recommended)
```bash
python -m venv .venv
# Windows (PowerShell)
.\.venv\Scripts\Activate.ps1
```

### 3) Install dependencies
This repo currently uses Django only:
```bash
python -m pip install --upgrade pip
pip install Django
```

### 4) Run migrations
```bash
python manage.py migrate
```

### 5) Start the development server
```bash
python manage.py runserver
```

Open: http://127.0.0.1:8000/

## Notes
- `db.sqlite3` is intentionally not committed (it’s a local dev database).
- If you add more dependencies later, consider adding a `requirements.txt`.
