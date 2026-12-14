# FastAPI Blog API

This is a small blog API project I use to learn and practice FastAPI. It is
intended as a learning project and a place to explore API development concepts.

## What it covers

- FastAPI routes and request/response validation with Pydantic
- SQLAlchemy models and PostgreSQL persistence
- User registration and email/password login
- Password hashing and bearer-token authentication
- Blog creation, retrieval, update, and deletion
- Per-user blog access, pagination, and title search
- Interactive API documentation

## Setup

Create and activate a virtual environment, then install the packages used by
the app:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install fastapi uvicorn sqlalchemy psycopg2-binary python-dotenv python-jose passlib[bcrypt] pydantic[email]
```

Create a PostgreSQL database and add a `.env` file in the project root:

```dotenv
DB_URL=postgresql+psycopg2://username:password@localhost:5432/database_name
SECRET_KEY=replace-with-a-long-random-secret
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

Keep `.env` private; it is excluded from Git. Replace the example database
connection and secret with values for your local setup.

## Run the API

From the project root, start the development server:

```powershell
uvicorn main:app --reload
```

The API is available at `http://127.0.0.1:8000`. FastAPI's interactive
documentation is at `http://127.0.0.1:8000/docs`; the alternative ReDoc page is
at `http://127.0.0.1:8000/redoc`.

## Main endpoints

| Method | Path | Purpose |
| --- | --- | --- |
| `GET` | `/healthcheck` | Check that the API is running |
| `POST` | `/register` | Register a user |
| `POST` | `/login` | Log in and receive a bearer token |
| `POST` | `/blogs` | Create a blog (authenticated) |
| `GET` | `/blogs` | List the current user's blogs (authenticated; supports `page`, `limit`, and `search`) |
| `GET` | `/blogs/{id}` | Retrieve a blog |
| `PUT` | `/blogs/{id}` | Update the current user's blog (authenticated) |
| `DELETE` | `/blogs/{id}` | Delete the current user's blog (authenticated) |

Use the `/docs` page to inspect request and response schemas and try the
endpoints.
