# Employee Assessment API (FastAPI + MongoDB)

Modular implementation split into modules for DB, models, services, auth, and API.
Includes Docker Compose for MongoDB + the app.

## Requirements
- Docker & docker-compose (recommended)
- Or Python 3.10+, virtualenv

## Run with docker-compose (recommended)
1. Build and start services
   ```bash
   docker-compose up --build
   ```
2. The API will be available at `http://localhost:8000` and docs at `http://localhost:8000/docs`.

## Run locally without Docker
1. Ensure MongoDB is running on `mongodb://localhost:27017`.
2. Create and activate venv, install requirements:
   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
3. Start the app
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

## Default demo user (for JWT token)
- username: `alice`
- password: `testpassword`

## Endpoints
- `POST /token` : get JWT token using form data `username` + `password`
- `POST /employees` : create employee (protected)
- `GET /employees/{employee_id}` : get employee details
- `PUT /employees/{employee_id}` : update employee (protected)
- `DELETE /employees/{employee_id}` : delete employee (protected)
- `GET /employees` : list employees (supports `department`, `skip`, `limit`)
- `GET /employees/avg-salary` : average salary by department
- `GET /employees/search?skill=Python` : search by skill
