# Car Dealership Backend

REST API where customers reserve cars and a manager manages inventory and approves reservations.
Based on the PRO2002 sample skeleton. Work in progress.

## Run locally
    python -m venv .venv
    source .venv/bin/activate      # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    python app.py

Check: http://127.0.0.1:5000/health

## Run tests
    pytest

## Run with Docker
    docker build -t dealership .
    docker run -p 5000:5000 dealership

## Configuration
Set `SECRET_KEY` (at least 32 characters) to keep logins valid across restarts.

## Authentication
`POST /auth/register` and `POST /auth/login` take `{"email": "...", "password": "..."}`.
Send the token as `Authorization: Bearer <token>`.

Create a manager: `flask --app app create-manager boss@example.com`

## Cars
`GET /cars` lists all cars. `POST /cars` (manager only) takes
`{"make": "Volvo", "model": "V60", "year": 2022, "price": 300000}`.
