# Expense Tracker API

A RESTful Expense Tracker API built with **FastAPI**, **SQLModel**, and **SQLAlchemy** (with SQLite by default), supporting CRUD operations, filtering, pagination, and clean error handling.

## Features

- **Create Expenses (`POST /expense/`)**: Add new expense records with automatic or parsed timestamps.
- **List Expenses (`GET /expense/`)**: Filter by expense ID (`exp_id`) and paginate results using `skip` and `limit`.
- **Get Single Expense (`GET /expense/{exp_id}`)**: Retrieve a specific expense by ID, returning `404 Not Found` if missing.
- **Delete Expense (`DELETE /expense/{exp_id}`)**: Remove an expense record from the database with `404 Not Found` handling when the ID does not exist.
- **Interactive API Docs**: Built-in Swagger UI (`/docs`) and ReDoc (`/redoc`) via FastAPI.

## Project Structure

```text
Expense_Tracker_API/
├── models.py          # SQLModel table & Pydantic request/response schemas
├── routes/
│   └── crud.py        # Expense CRUD endpoints
├── main.py            # FastAPI app initialization & router registration
├── requirements.txt   # Project dependencies
└── README.md
```

`Expenses.db` is generated automatically when the application starts up.


## Future Improvements

- **Search Expense**: Add keyword search across expense descriptions (e.g., `?search=lunch`)
- **Filter By Category**: Support querying expenses by category (e.g., `?category=Food`)
- **Export Data to CSV File**: Add an export endpoint (e.g., `GET /expense/export`) that streams filtered or all expense records as a downloadable `.csv` file for spreadsheets
- **Filter By Date**: Allow filtering expenses by a single date or date range (`start_date` and `end_date`)
