# Country API (FastAPI + SQLite)

A backend-focused API that syncs country data from an external source, stores it in SQLite, and provides dynamic filtering endpoints.

This project is designed to demonstrate backend development skills including API design, SQL querying, filtering logic, and testing.

---

## Project Focus

⚠️ This project is intentionally backend-focused.

A minimal frontend is included only for basic manual testing.  
The primary goal of this project is backend API architecture and database interaction.

---

## Features

- Sync countries from external API
- Store data in SQLite
- Dynamic filtering:
  - By country
  - By region
  - By capital
  - By minimum population (>=)
- Case-insensitive matching
- Combined query filtering
- Automated endpoint testing using Pytest

---

## Tech Stack

- FastAPI
- SQLite
- Pytest

---

## Setup

1. Clone the repository

2. Create virtual environment:

```bash
python -m venv venv