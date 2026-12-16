# Technical environment

This repository starts with no application code. Everything below is
created by AI-DLC, stage by stage. Follow it exactly, so every team builds
the same shape of product.

## Stack
- Backend: Python 3.12 or later, FastAPI, the standard library `sqlite3` module
- Frontend: React 18 with Vite, plain JavaScript (no TypeScript), Node.js 24
- Database: SQLite in development. PostgreSQL in the Docker deploy, chosen
  by the `DATABASE_URL` environment variable
- Tests: pytest for the backend, Vitest and Testing Library for the frontend
- Lint: ruff for the backend

## Project layout
```
backend/
  pyproject.toml          package "roombooker", dev extras: pytest, ruff, httpx
  roombooker/api.py       the FastAPI app, every route under /api
  roombooker/db.py        the only module that talks to the database
  tests/                  pytest tests
frontend/
  package.json            scripts: dev, build, test
  vite.config.js          forwards /api to http://localhost:8000
  src/                    React components and pages
  src/styles.css          all styles
Makefile                  the commands below
```

## Commands (the Makefile)
| Command | Does |
|---|---|
| `make setup` | Creates `backend/.venv`, installs the backend with dev extras, runs `npm install` in `frontend/` |
| `make backend` | Starts the API on port 8000 with reload |
| `make frontend` | Starts Vite on port 5173 |
| `make test` | Runs the backend tests |
| `make verify` | ruff, backend tests, frontend tests and the frontend build. The one check for everything |

The Makefile uses `python3.12` when it is installed, otherwise `python3`.

## How the pieces connect
- Every API route starts with `/api`
- In development, Vite forwards `/api` to the backend on port 8000
- In the deploy, nginx serves the frontend build on port 8080 and forwards
  `/api` to the backend. The deploy is created in the Operation phase

## Rules
- The first slice (the walking skeleton) includes a health route,
  `GET /api/health` returning `{"status": "ok"}`, and a badge on the page that
  says "API connected" when that route answers.
- The database must enforce that bookings never overlap, on SQLite and on
  PostgreSQL. Do not rely only on a check in Python before inserting.
  Two requests can arrive at once.
- Times are local office time, as ISO 8601 strings without a time zone.
- Every endpoint returns errors as JSON: `{"detail": "<message>"}`.
- The frontend shows the `detail` message to the user. A 409 must say
  clearly that the room is already booked.
- The user's name comes from the `X-User` request header. There is no sign-in.
- Write the test first for every behaviour. Never change an existing
  assertion to make a test pass.

## Deployment (Operation phase)
- Docker Compose on the team's mob laptop: PostgreSQL, the API, and nginx
  serving the frontend on port 8080. No cloud account
- CI: GitHub Actions running `make verify` and building both images on
  every push

## Prohibited
| Prohibited | Reason | Use instead |
|---|---|---|
| requests | One HTTP client only, with async support | httpx |
| An ORM for the booking rule | The rule must be visible in the schema | Plain SQL with a constraint |
| A CSS framework or UI kit | Keep the frontend small and readable | Plain CSS in `src/styles.css` |
| TypeScript | Keep the workshop code easy to read | Plain JavaScript |
| Docker for local development | Not every laptop has it | Docker only for the deploy, on the mob laptop |

## Example code
Every API endpoint follows this shape:

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/api/health")
def health() -> dict:
    return {"status": "ok"}
```

Every page loads data like this:

```jsx
import { useEffect, useState } from "react";

export default function HealthBadge() {
  const [ok, setOk] = useState(null);
  useEffect(() => {
    fetch("/api/health")
      .then((r) => setOk(r.ok))
      .catch(() => setOk(false));
  }, []);
  if (ok === null) return <span className="badge">Checking API</span>;
  return <span className="badge">{ok ? "API connected" : "API not reachable"}</span>;
}
```
