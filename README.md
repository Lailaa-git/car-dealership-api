# Car Dealership Backend

REST API where customers reserve cars and a manager manages inventory and approves reservations.
Based on the PRO2002 sample skeleton. 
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
    docker run --name dealership -p 5000:5000 -e SECRET_KEY=replace-with-a-long-random-string-32chars dealership

Create a manager in the running container (second terminal):

    docker exec -it dealership flask --app app create-manager boss@example.com

## Configuration
Set `SECRET_KEY` (at least 32 characters) to keep logins valid across restarts.

## Authentication
`POST /auth/register` and `POST /auth/login` take `{"email": "...", "password": "..."}`.
Send the token as `Authorization: Bearer <token>`.

Create a manager: `flask --app app create-manager boss@example.com`

## Cars
`GET /cars` lists all cars. `POST /cars` (manager only) takes
`{"make": "Volvo", "model": "V60", "year": 2022, "price": 300000}`.

## Reservations
- `POST /reservations` (customer): `{"car_id": 1}`
- `GET /reservations` (manager)
- `POST /reservations/<id>/approve` or `/reject` (manager)

Only available cars can be reserved, and a customer can have one active reservation.

## Example
    curl -X POST http://127.0.0.1:5000/auth/login -H "Content-Type: application/json" \
      -d '{"email": "boss@example.com", "password": "password123"}'

## Architecture
routes (HTTP) -> services (business rules) -> repositories (SQL).

## Known limitations and future improvements
- Reservations do not expire and cannot be cancelled by the customer.
- Cars cannot be edited or deleted, and there is no sales process.
- Data in the Docker container is lost when the container is removed.
