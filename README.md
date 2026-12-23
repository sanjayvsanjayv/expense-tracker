# Expense Tracker

A Flask app to add expenses, list them and see the total.
Data is kept in memory and resets when the app restarts.

## Run locally (Windows)
    python -m venv .venv
    .venv\Scripts\activate
    pip install -r requirements.txt
    python app.py

Open http://127.0.0.1:5000

## Run with Docker
    docker build -t expense-tracker:v1 .
    docker run -d --name expense-tracker -p 5000:5000 expense-tracker:v1
