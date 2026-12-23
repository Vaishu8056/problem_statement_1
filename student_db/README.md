# Problem Statement 1: Python Data Pipelines, SQLite & Visualization

This repository contains Python solutions for the three data-handling tasks in Problem Statement 1: fetching book metadata from a REST API into SQLite, serving and visualizing student test scores from an API, and importing user records from a CSV file into SQLite.

## Technologies Used
- Python 3
- `requests` / `urllib` (HTTP API calls)
- `sqlite3` (Local relational database)
- `csv` (CSV file parsing)
- `matplotlib` (Bar chart visualization)

## Project Structure
- `book.py` – Fetches book records (`title`, `author`, `publication_year`) from an external REST API, stores them in `books.db`, and displays the stored entries.
- `student_db/server.py` – Lightweight local REST API serving student test scores in JSON format.
- `student_db/student_scores.py` – Fetches student scores from the API, calculates the average score, and generates `student_scores.png`.
- `student_db/csv_to_db.py` – Reads user records (`name`, `email`) from `users.csv` and inserts them into `users.db`.
- `student_db/users.csv` – Sample input CSV dataset.

## Documented Assumptions
- **Books API (`book.py`):** Queries a public REST API returning book JSON metadata, handles missing author/year fields gracefully, and stores unique entries in `books.db`.
- **Student Scores API (`server.py` & `student_scores.py`):** Since no external student-score API URL was provided, a local mock REST server (`server.py`) serves student test scores in JSON so `student_scores.py` can fetch them over HTTP, compute the mean score, and save the bar chart (`student_scores.png`).
- **CSV Import (`csv_to_db.py`):** Assumes `users.csv` contains `name` and `email` columns, validates rows, and inserts records into `users.db` without duplicating existing emails.

## How to Run

1. **Task 1 — Books API to SQLite:**
```bash
python book.py
```

2. **Task 2 — Student Scores API & Visualization:**
Start the mock API server in one terminal:
```bash
cd student_db
python server.py
```
In a second terminal, fetch the data and generate the bar chart:
```bash
cd student_db
python student_scores.py
```

3. **Task 3 — CSV to SQLite Import:**
```bash
cd student_db
python csv_to_db.py
```

## Output Artifacts
- `books.db` – SQLite database storing retrieved book records.
- `student_db/student_scores.png` – Bar chart visualizing student test scores and the average score.
- `student_db/users.db` – SQLite database populated from `users.csv`.
