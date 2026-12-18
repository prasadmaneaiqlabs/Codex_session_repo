# Repository Guidelines

## Project Overview

CodexLab is a Python learning project built around a small task-tracker API. It lets clients list, view, create, and complete tasks using HTTP requests. FastAPI handles the API, Pydantic validates data, and a local JSON file stores task records. There is no separate frontend or database.

The repository is also a hands-on lab: contributors inspect the code, reproduce issues, make targeted changes, and verify their work. The starter implementation deliberately contains a broken status filter, completion that is not saved, and an unimplemented text search. Treat these as exercises unless the assigned task asks you to fix them.

## Project Structure & Module Organization

- `app/main.py`: API routes, request handling, and HTTP errors.
- `app/schemas.py`: task models, field validation, status, and priority values.
- `app/service.py`: task operations, including filtering and completion.
- `app/store.py`: JSON file access and task ID generation.
- `data/tasks.json`: sample task records and runtime storage.
- `README.md`: setup instructions and lab exercises; `docs/`: supporting guides.
- `requirements.txt`: Python dependencies. There is no dedicated test or frontend asset directory yet.

A typical request flows from a route in `main.py` to a service function, which uses `store.py` to access the JSON file. Keep changes in the appropriate layer.

## Build, Test, and Development Commands

Use Python 3.11 or later. From the repository root:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

These commands create an environment, install dependencies, and start the development server. On macOS or Linux, use `.venv/bin/python` in place of the Windows path. Visit `http://127.0.0.1:8000/docs` for interactive API documentation and `/health` for a basic health check. No separate build step is configured.

Useful endpoints include `GET /tasks`, `GET /tasks/{task_id}`, `POST /tasks`, and `POST /tasks/{task_id}/complete`. Use the interactive docs to supply a JSON body when creating a task and to inspect responses.

## Coding Style & Naming Conventions

Follow the existing Python style: four-space indentation, type hints, descriptive `snake_case` functions and variables, and `PascalCase` model classes. Keep HTTP handling in `main.py`, validation in `schemas.py`, task logic in `service.py`, and persistence in `store.py`. No formatter or linter is configured in this repository.

## Testing Guidelines

No automated test framework or coverage threshold is currently configured. Verify changes with the relevant API requests and the examples in the README; check both successful and missing-task cases where appropriate. For persistence changes, read the task again after a write. If adding automated tests, place them in `tests/` and use descriptive names such as `test_create_task.py` and `test_create_task`.

API requests can modify `data/tasks.json`. Review its diff after testing and avoid including incidental runtime changes in a commit; do not discard changes that belong to the user.

## Commit & Pull Request Guidelines

Recent commits use short, imperative descriptions, sometimes with a scope prefix (for example, `docs: align ...`). Choose a concise subject that describes the change. For pull requests, explain the problem and behavior change, list the verification performed, and link any relevant issue. Include screenshots only when they help reviewers assess a visual change.
