# Task Tracker: Project Guide

## 1. What is this project?

CodexLab is a small **task tracker API** and a practice project for learning to work with a codebase. An API lets another program, or a user through the interactive documentation, send requests and receive responses. This project does not provide a separate graphical task-management website.

The app is built with **Python and FastAPI**. It stores task records in a local JSON file instead of a database. A task has an ID, title, description, status (`open` or `done`), priority, creation time, and an optional completion time.

You can use it to list tasks, view one task, create a task, and request that a task be completed. The project deliberately includes bugs and an incomplete search feature for the lab exercises; these are described below.

## 2. Main pieces

| File | Simple explanation |
| --- | --- |
| `app/main.py` | The front door: defines the API endpoints and handles HTTP requests. |
| `app/schemas.py` | Defines the shape of task data and validates input. |
| `app/service.py` | Contains the task operations and business rules. |
| `app/store.py` | Reads and writes the task data file and generates IDs. |
| `data/tasks.json` | Stores the tasks on disk. |
| `requirements.txt` | Lists the Python dependencies. |

## 3. Data flow diagram (DFD)

The arrows show where information travels. The JSON file is the data store; the service decides what to do with the data.

```mermaid
flowchart LR
    U[User or client] -->|HTTP request| A[FastAPI routes\napp/main.py]
    A -->|Validate input / format output| V[Schemas\napp/schemas.py]
    A -->|Call task operation| S[Task service\napp/service.py]
    S -->|Load or save tasks| P[Storage functions\napp/store.py]
    P -->|Read or write JSON| D[(data/tasks.json)]
    D -->|Task records| P
    P -->|Task records| S
    S -->|Result| A
    A -->|JSON response| U
```

For a read request, data flows from the file back to the client. Creating a task also writes the updated list to the file. The current completion operation returns an updated task but does **not** save it.

## 4. Example request flow: list tasks

```mermaid
flowchart TD
    A[Client sends GET /tasks] --> B[main.py receives request]
    B --> C[service.py calls load_tasks]
    C --> D[store.py reads data/tasks.json]
    D --> E[Service processes task list]
    E --> F[FastAPI validates and returns JSON]
    F --> G[Client sees the tasks]
```

For a new task, the flow is similar: `POST /tasks` validates the supplied fields, creates an ID and timestamps, adds the task to the list, and saves the list to JSON. A missing task ID returns a `404` response when viewing or completing a task.

## 5. API at a glance

| Request | Purpose |
| --- | --- |
| `GET /health` | Check that the app responds. |
| `GET /tasks` | List tasks. The endpoint accepts `status` and `q` parameters, subject to the current limitations below. |
| `GET /tasks/{task_id}` | Get one task by ID. |
| `POST /tasks` | Create a task using a JSON request body. |
| `POST /tasks/{task_id}/complete` | Request completion of a task. |

Example body for `POST /tasks`:

```json
{
  "title": "Plan the workshop",
  "description": "Prepare the agenda",
  "priority": "medium"
}
```

The title must be 3–80 characters. Description is optional and can be up to 200 characters. Priority can be `low`, `medium`, or `high`; it defaults to `medium`.

## 6. Current lab limitations

- **Status filtering:** the service compares against the literal word `status`, so filtering does not work correctly.
- **Completion:** the response shows the task as done, but the change is not saved to the JSON file.
- **Search:** the route accepts `q`, but the service does not yet apply it.

These are intentional starting points for the lab, not features to rely on until fixed.

## 7. Run and explore

From the project folder on Windows, install dependencies and start the server:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

The commands assume the existing `.venv` virtual environment is available; create one first with `python -m venv .venv` if needed. Open [the interactive API docs](http://127.0.0.1:8000/docs) to try the endpoints, or visit [the health check](http://127.0.0.1:8000/health). Stop the server with `Ctrl+C` in its terminal.
