# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

Room Booker: staff book meeting rooms by time slot in a web page, and a room is never double-booked. There is no application code yet. AI-DLC builds it stage by stage from `docs/vision.md` (what to build) and `docs/technical-environment.md` (how to build it). Read both before you change the product.

## Rules that stop real mistakes
- **Bookings must never overlap, and the database enforces it** on both SQLite and PostgreSQL, with plain SQL and a constraint. A Python check before the insert is not enough, because two requests can arrive at once. Don't put this rule in an ORM.
- **Tests come first, and assertions are fixed.** Never change an existing assertion to make a test pass: fix the code or ask a person. A hook blocks Edits that change `assert` lines under `tests/`. Don't get around it by rewriting the file with Write.
- **Don't edit the AI-DLC framework:** `.claude/` (including `.claude/CLAUDE.md`, `settings.json`, agents, hooks and tools), `aidlc.settings.json`, `.aidlc-version`. Don't hand-edit `aidlc/` records such as `aidlc-state.md`, the audit shards or memory files. AI-DLC writes those.
- Only `backend/roombooker/db.py` talks to the database. The `DATABASE_URL` environment variable picks PostgreSQL in the deploy. SQLite is the dev default.
- Every route goes under `/api`. Errors are always JSON `{"detail": "<message>"}`. The frontend shows `detail`, and a 409 must say clearly that the room is already booked.
- Times are local office time, ISO 8601 with no time zone.
- The user is identified by the `X-User` header. There is no sign-in.
- Never use `requests` (use `httpx`), TypeScript, a CSS framework or UI kit (use plain CSS in `frontend/src/styles.css`), or Docker for local development. Docker is only for the deploy.
- `git push` and `curl` are denied, and so is reading `.env*`. The person pushes to `origin`. `template` is the workshop starter and must never be pushed to.

## Stack and layout (planned, per technical-environment.md)
- Backend: Python 3.12+, FastAPI, stdlib `sqlite3`, package `roombooker` in `backend/`. All routes are in `roombooker/api.py`. Tests use pytest in `backend/tests/`. Lint with ruff.
- Frontend: React 18 + Vite, plain JS, Node 24, in `frontend/`. Tests use Vitest + Testing Library.
- Dev wiring: Vite runs on 5173 and forwards `/api` to the API on 8000. In the deploy (Operation phase), Docker Compose runs PostgreSQL, the API and nginx on 8080. CI is GitHub Actions running `make verify` and building both images.
- Walking skeleton: `GET /api/health` returns `{"status": "ok"}`, and the page shows an "API connected" badge.

## Commands (Makefile, once created)
- `make setup`: creates `backend/.venv`, installs the backend with dev extras, runs `npm install`.
- `make backend` / `make frontend`: dev servers on 8000 / 5173.
- `make test`: backend tests. For a single test: `pytest backend/tests/test_x.py::test_name`.
- `make verify`: ruff, backend tests, frontend tests and the build. This is the one check to run before calling work done.

## Workflow
- Start or resume with `/aidlc`. Check the setup with `/aidlc --doctor`. The suggested start from README: `/aidlc workshop --depth minimal --project-type greenfield Read docs/vision.md and build what it describes`.
- Open questions in `docs/vision.md` (business hours, slot granularity, maximum length, what happens to bookings when a room is removed) belong to the facilitator. Ask about them; don't invent answers.
