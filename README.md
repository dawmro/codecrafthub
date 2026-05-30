# CodeCraftHub

CodeCraftHub is a beginner-friendly Python project that teaches the basics of building a REST API with Flask. It lets developers keep track of courses they want to learn by storing course data in a simple `courses.json` file instead of using a database.[cite:61][cite:67]

The project is designed for people who are learning APIs for the first time. It focuses on the most common REST ideas: creating data, reading data, updating data, deleting data, validating input, and testing API behavior.[cite:45][cite:72]

## Project Overview

In CodeCraftHub, each course record includes a name, description, target date, learning status, auto-generated ID, and creation timestamp. The API exposes these records through standard HTTP endpoints so beginners can practice how clients send requests and how servers return JSON responses with status codes like 200, 201, 400, and 404.[cite:67][cite:72]

This project avoids extra complexity on purpose. There is no login system, no frontend requirement, and no database setup, which makes it easier to focus on understanding REST API fundamentals in Flask.[cite:61][cite:72]

## Features

- Build a REST API using **Flask**.[cite:61]
- Store data in a local `courses.json` file instead of a database.[cite:61]
- Create, read, update, and delete courses with CRUD endpoints.[cite:72]
- Validate required fields such as `name`, `description`, `target_date`, and `status`.[cite:72]
- Restrict `status` to `Not Started`, `In Progress`, or `Completed`.
- Auto-generate `id` values starting from 1.
- Auto-generate a `created_at` timestamp when a course is created.
- Return beginner-friendly JSON error messages for invalid requests.
- Test the API with `pytest` and Flask’s test client.[cite:45][cite:71]

## Project Structure

```text
codecrafthub/
├── app.py
├── courses.json
├── test_app.py
├── requirements.txt
└── README.md
```

### What each file does

- `app.py` — the main Flask application that defines the API routes and logic.
- `courses.json` — the local JSON file used to save course data.
- `test_app.py` — automated tests for the API.
- `requirements.txt` — project dependencies such as Flask and pytest.
- `README.md` — project documentation and usage guide.

## Installation

Follow these steps carefully.

### 1. Install Python

Make sure Python 3 is installed on your computer. You can verify this by running one of these commands in a terminal:[cite:61]

```bash
python --version
```

or

```bash
python3 --version
```

### 2. Create a project folder

```bash
mkdir codecrafthub
cd codecrafthub
```

### 3. Create a virtual environment

Flask recommends using a virtual environment so project packages stay isolated from the rest of your system.[cite:61]

#### macOS / Linux

```bash
python3 -m venv .venv
```

#### Windows

```bash
py -3 -m venv .venv
```

### 4. Activate the virtual environment

#### macOS / Linux

```bash
. .venv/bin/activate
```

#### Windows

```bash
.venv\Scripts\activate
```

When the environment is active, your terminal usually shows the environment name at the start of the line.[cite:61]

### 5. Install dependencies

Install Flask first, then pytest for testing.[cite:61][cite:45]

```bash
pip install Flask pytest
```

### 6. Create the project files

Add these files to your project folder:

- `app.py`
- `test_app.py`
- `README.md`

You do not need to manually create `courses.json` if your `app.py` already creates it automatically when the app starts.

### 7. Optional: create a requirements file

```bash
pip freeze > requirements.txt
```

Later, someone else can install dependencies with:

```bash
pip install -r requirements.txt
```

## Run the Application

After activating the virtual environment and making sure `app.py` exists, start the application with:

```bash
python app.py
```

By default, Flask’s development server usually runs on `http://127.0.0.1:5000`.[cite:61]

If your `app.py` includes `app.run(debug=True)`, Flask will restart automatically when you save changes during development. Debug mode is useful for learning, but it should only be used for development, not production.[cite:61]

## How the API Works

This API follows common REST conventions. Each route works with the `courses` resource, and each HTTP method has a different purpose such as creating, reading, updating, or deleting records.[cite:72]

### Course fields

Each course should contain:

```json
{
  "id": 1,
  "name": "Flask REST API Basics",
  "description": "Learn CRUD with Flask",
  "target_date": "2026-06-30",
  "status": "In Progress",
  "created_at": "2026-05-30T22:00:00Z"
}
```

### Allowed status values

Use only these values:

- `Not Started`
- `In Progress`
- `Completed`

### Status code guide

| Code | Meaning |
|------|---------|
| `200 OK` | Request succeeded.[cite:67][cite:72] |
| `201 Created` | New resource was created successfully.[cite:67][cite:72] |
| `400 Bad Request` | Request data is missing or invalid.[cite:67][cite:72] |
| `404 Not Found` | Requested course does not exist.[cite:67][cite:72] |

## API Endpoints

### 1. Create a course

**Endpoint**

```http
POST /api/courses
```

**Example request body**

```json
{
  "name": "Flask REST API Basics",
  "description": "Learn routing, JSON handling, and CRUD with Flask",
  "target_date": "2026-06-30",
  "status": "In Progress"
}
```

**curl example**

```bash
curl -X POST http://127.0.0.1:5000/api/courses \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Flask REST API Basics",
    "description": "Learn routing, JSON handling, and CRUD with Flask",
    "target_date": "2026-06-30",
    "status": "In Progress"
  }'
```

**Example success response**

```json
{
  "message": "Course added successfully.",
  "course": {
    "id": 1,
    "name": "Flask REST API Basics",
    "description": "Learn routing, JSON handling, and CRUD with Flask",
    "target_date": "2026-06-30",
    "status": "In Progress",
    "created_at": "2026-05-30T22:37:00.000000Z"
  }
}
```

### 2. Get all courses

**Endpoint**

```http
GET /api/courses
```

**curl example**

```bash
curl http://127.0.0.1:5000/api/courses
```

**Example success response**

```json
[
  {
    "id": 1,
    "name": "Flask REST API Basics",
    "description": "Learn routing, JSON handling, and CRUD with Flask",
    "target_date": "2026-06-30",
    "status": "In Progress",
    "created_at": "2026-05-30T22:37:00.000000Z"
  }
]
```

### 3. Get one course

**Endpoint**

```http
GET /api/courses/<id>
```

**curl example**

```bash
curl http://127.0.0.1:5000/api/courses/1
```

**Example success response**

```json
{
  "id": 1,
  "name": "Flask REST API Basics",
  "description": "Learn routing, JSON handling, and CRUD with Flask",
  "target_date": "2026-06-30",
  "status": "In Progress",
  "created_at": "2026-05-30T22:37:00.000000Z"
}
```

### 4. Update a course

**Endpoint**

```http
PUT /api/courses/<id>
```

**Example request body**

```json
{
  "name": "Advanced Flask REST API",
  "description": "Update the course with validation and full CRUD practice",
  "target_date": "2026-07-15",
  "status": "Completed"
}
```

**curl example**

```bash
curl -X PUT http://127.0.0.1:5000/api/courses/1 \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Advanced Flask REST API",
    "description": "Update the course with validation and full CRUD practice",
    "target_date": "2026-07-15",
    "status": "Completed"
  }'
```

**Example success response**

```json
{
  "message": "Course updated successfully.",
  "course": {
    "id": 1,
    "name": "Advanced Flask REST API",
    "description": "Update the course with validation and full CRUD practice",
    "target_date": "2026-07-15",
    "status": "Completed",
    "created_at": "2026-05-30T22:37:00.000000Z"
  }
}
```

### 5. Delete a course

**Endpoint**

```http
DELETE /api/courses/<id>
```

**curl example**

```bash
curl -X DELETE http://127.0.0.1:5000/api/courses/1
```

**Example success response**

```json
{
  "message": "Course with id 1 deleted successfully."
}
```

## Common Error Examples

### Missing required fields

**Request**

```json
{
  "name": "Incomplete Course"
}
```

**Example response**

```json
{
  "errors": [
    "'description' is required.",
    "'target_date' is required.",
    "'status' is required."
  ]
}
```

### Invalid status value

**Request**

```json
{
  "name": "Bad Status Course",
  "description": "Testing invalid status",
  "target_date": "2026-06-30",
  "status": "Paused"
}
```

**Example response**

```json
{
  "errors": [
    "Invalid status. Allowed values are: Not Started, In Progress, Completed."
  ]
}
```

### Invalid date format

**Request**

```json
{
  "name": "Bad Date Course",
  "description": "Testing invalid date format",
  "target_date": "30-06-2026",
  "status": "Not Started"
}
```

**Example response**

```json
{
  "errors": [
    "Invalid target_date. Use format YYYY-MM-DD."
  ]
}
```

### Course not found

**Example response**

```json
{
  "error": "Course with id 999 not found."
}
```

## Testing Instructions

Flask’s testing documentation recommends using `pytest` for application tests, and this project includes a `test_app.py` file designed for that workflow.[cite:45][cite:71]

### 1. Install pytest

```bash
pip install pytest
```

### 2. Run all tests

```bash
pytest test_app.py
```

### 3. Run tests with more detail

```bash
pytest -v test_app.py
```

### 4. What the tests cover

The test file checks:

- Course creation success.
- Reading all courses.
- Reading one course by ID.
- Updating a course.
- Deleting a course.
- Missing required fields.
- Invalid status values.
- Invalid date format.
- Course not found errors.
- Auto-incrementing IDs.

Flask’s test client allows these tests to run without manually starting the development server, which makes automated testing faster and easier.[cite:45]

## Troubleshooting

### Problem: `ModuleNotFoundError: No module named 'flask'`

**Cause:** Flask is not installed in the active environment.

**Fix:**

```bash
pip install Flask
```

Also make sure your virtual environment is activated before running the app.[cite:61]

### Problem: `pytest: command not found`

**Cause:** Pytest is not installed.

**Fix:**

```bash
pip install pytest
```

### Problem: `Address already in use`

**Cause:** Another app is already using port 5000.

**Fix:** stop the other process or change the port in `app.run(...)`.

Example:

```python
app.run(debug=True, port=5001)
```

### Problem: `courses.json` is missing

**Cause:** The file has not been created yet.

**Fix:** Start the application. If your code includes the automatic file creation logic, the file should be created on startup.

### Problem: API returns `400 Bad Request`

**Cause:** The request body may be missing fields, may use an invalid `status`, or may use the wrong date format. A 400 response usually means the client sent invalid data.[cite:67][cite:72]

**Fix:** Check that:

- `name` is present.
- `description` is present.
- `target_date` uses `YYYY-MM-DD`.
- `status` is one of `Not Started`, `In Progress`, or `Completed`.
- JSON syntax is valid.

### Problem: API returns `404 Not Found`

**Cause:** The requested course ID does not exist. In REST APIs, 404 means the resource could not be found.[cite:67][cite:72]

**Fix:** Call `GET /api/courses` first and confirm that the ID exists before using `GET /api/courses/<id>`, `PUT /api/courses/<id>`, or `DELETE /api/courses/<id>`.

### Problem: JSON parsing errors

**Cause:** The request body is not valid JSON or the `Content-Type` header is missing.

**Fix:** When using `curl`, include this header:

```bash
-H "Content-Type: application/json"
```

And make sure the JSON body is correctly formatted with quotes, commas, and brackets.[cite:45]

## Learning Tips

If this is your first REST API project, focus on understanding one endpoint at a time. Start with `POST /api/courses` and `GET /api/courses`, then move to `GET /api/courses/<id>`, `PUT`, and `DELETE` after you are comfortable with request bodies, response JSON, and status codes.[cite:72]

A useful way to learn is to change one field, rerun the request, and watch how the response changes. This helps connect HTTP methods, JSON structure, validation rules, and stored data in `courses.json`.[cite:45][cite:72]
