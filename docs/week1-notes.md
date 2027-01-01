# Week 1 notes

## The path of a request

```
JSON → schema → route → service → session → Postgres
JSON ← read schema ← route ← service ←────────┘
```

## Tools

| Name | What it is |
|---|---|
| FastAPI | Matches a URL to a function; turns JSON into Python and back |
| Uvicorn | The server that listens on a port and passes requests to the app |
| Pydantic | Checks the data coming in and shapes the data going out |
| Postgres | The database, which stores rows permanently |
| SQLAlchemy | Lets Python talk to Postgres using classes instead of SQL |
| Alembic | Runs changes to the table design, in order |
| Docker | Runs Postgres in a container; a **volume** keeps its data |
| uv | Installs libraries: `pyproject.toml` is the list, `uv.lock` the exact versions |
| pytest | Runs the tests |

## Words

- **Model:** a class that describes a database table.
- **Schema:** a class that describes the JSON coming in or going out.
- **Route:** links a URL to a function; the only place for status codes.
- **Service:** the business rules; knows nothing about the web.
- **Session:** one conversation with the database. `add` → `commit`, or `rollback` if it fails.
- **Migration:** a file with one change to the table design.
- **Constraint:** a rule Postgres enforces, such as unique, check or foreign key.
- **Primary key:** identifies a row. **Foreign key:** points to a row in another table.
- **`Depends`:** FastAPI builds what the route needs, such as a session or the current user.
- **Fixture:** setup that pytest runs before a test.
- **Hash:** one-way scramble of a password. **Salt:** random text mixed in.
- **JWT:** a signed token with the user id and an expiry; readable, but can't be changed unnoticed.

## Status codes

| Code | Meaning |
|---|---|
| `200` / `201` | OK / created |
| `401` | I don't know who you are |
| `403` | I know you, but you're not allowed |
| `404` | Not found |
| `409` | Clashes with something already saved |
| `422` | Bad input |
| `500` | Our app broke |

## What goes where

Each folder has one job, so it has only one reason to change.

| Folder | Its job | Goes here | Why separate? |
|---|---|---|---|
| `app/api/` | Talk to the web | URLs, status codes, reading the token | If a URL changes, the business rules don't |
| `app/schemas/` | Check the JSON | `InvoiceCreate`, `InvoiceRead` | What users see can differ from what we store (no `password_hash`) |
| `app/services/` | Business rules | `create_invoice`, `authenticate_user` | A background job can use them with no web request |
| `app/models/` | Describe the tables | `Invoice`, `User` | It changes only when the table does, and then needs a migration |
| `tests/` | Check everything else | `test_...` functions, fixtures | Never runs in the real app |

| File in `app/` | Its job |
|---|---|
| `main.py` | Creates the app and connects the routers |
| `config.py` | Reads the settings from `.env` |
| `db.py` | Opens and closes sessions |
| `security.py` | Hashes passwords; makes and reads tokens |

A restaurant, to remember it:

- **api** = the waiter, who talks to customers
- **schemas** = the order form, which must be filled in properly
- **services** = the chef, who knows the recipes
- **models** = the labelled shelves in the storeroom

When unsure, ask in this order:

1. Does it mention a URL or status code? → `api`
2. Can the JSON alone show the problem? → `schemas`
3. Does it describe a table or column? → `models`
4. Is it a rule or a decision about invoices or users? → `services`

Imports go one way: `api` → `services` → `models`. A service never imports from `api`.

## Rules to remember

1. Money is `NUMERIC` / `Decimal`, never `float`.
2. If the request alone shows the problem, check it in the schema.
3. "Never twice" rules belong in the database.
4. Never trust the user to send `status` or `uploaded_by`.
5. Test the edges, and make sure a test can fail.

## Commands

```
source .venv/bin/activate
docker compose up -d
uvicorn app.main:app --reload
pytest
alembic revision --autogenerate -m "..."   # after changing a model
alembic upgrade head                       # apply it
```
