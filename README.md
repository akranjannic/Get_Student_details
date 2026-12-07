# Student Details FastAPI Backend

A lightweight FastAPI service exposing `GET /students/{roll_no}` to retrieve student details by roll number.

## Project Structure

- `main.py` — FastAPI application entry point (`app`).
- `app/models.py` — Pydantic `StudentResponse` and `ErrorResponse` models, plus `ROLL_NO_PATTERN`.
- `app/repository.py` — In-memory sample student dataset and lookup helper.
- `app/routers/students.py` — `GET /students/{roll_no}` router and path validation.
- `tests/test_students.py` — `pytest` integration tests for 200, 404, and 422 responses.

## Endpoint

### `GET /students/{roll_no}`

- **Path parameter `roll_no`**: `str` matching `^[A-Za-z0-9]{1,20}$` (1 to 20 ASCII letters or digits, supporting both numeric roll numbers like `101` and alphanumeric roll numbers like `CS2024001`; lookup is case-insensitive).
- **200 OK**: Returns `StudentResponse` JSON (`roll_no`, `name`, `course`, `department`, `year`, `semester`, `email`).
- **404 Not Found**: Returned when no student matches `roll_no`, with a descriptive `detail` message.
- **422 Unprocessable Entity**: Returned when `roll_no` violates the alphanumeric length/character format.

## Running Tests

From `get_Student_details`:

```powershell
.\.venv\Scripts\python.exe -m pytest -v
```

## Starting the Server

From `get_Student_details`:

```powershell
.\.venv\Scripts\python.exe -m uvicorn main:app --reload
```

Interactive OpenAPI docs will be available at `http://127.0.0.1:8000/docs`.
