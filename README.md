# CodeCraftHub

CodeCraftHub is a beginner-friendly REST API for managing programming courses.

The project allows users to create, view, update, and delete courses. Course information is stored locally in a JSON file, so no database is required.

This project is designed to help beginners learn:

- Python
- Flask
- REST APIs
- HTTP methods
- JSON request and response data
- CRUD operations
- API testing with `curl`

---

## What Is a REST API?

A REST API allows applications to communicate with each other over HTTP.

CodeCraftHub uses these HTTP methods:

|
 HTTP method 
|
 Purpose 
|
|
---
|
---
|
|
`GET`
|
 Read data 
|
|
`POST`
|
 Create new data 
|
|
`PUT`
|
 Update existing data 
|
|
`DELETE`
|
 Delete data 
|

For example:

```text
GET /api/courses
```

means:

> Get all courses.

---

# Features

CodeCraftHub includes the following features:

- Create a new course
- Get all courses
- Get one course by ID
- Update an existing course
- Delete a course
- Store data in a local `courses.json` file
- Automatically create `courses.json` if it does not exist
- Automatically generate course IDs
- Automatically generate course creation timestamps
- Validate required fields
- Validate course dates
- Validate course status values
- Return JSON responses
- Return useful error messages
- Handle courses that do not exist
- Handle invalid request data

---

# Technologies Used

- Python 3
- Flask
- JSON
- REST API
- `curl`

---

# Requirements

Before installing this project, install the following:

- Python 3.9 or newer
- VS Code or another code editor
- A terminal or command prompt
- `curl`, which is usually already installed on macOS, Linux, and Windows

Download Python from:

```text
https://www.python.org/downloads/
```

## Check your Python version

### Windows

```bash
python --version
```

### macOS or Linux

```bash
python3 --version
```

You should see output similar to:

```text
Python 3.11.5
```

---

# Installation

These instructions assume you are setting up CodeCraftHub from scratch.

## Step 1: Create the project folder

Create a folder named:

```text
codecrafthub
```

You can create it on your Desktop or inside your Documents folder.

Open the folder in VS Code.

Your project will eventually look like this:

```text
codecrafthub/
├── app.py
├── requirements.txt
├── README.md
├── courses.json
└── venv/
```

The `courses.json` file and `venv` folder are created during setup.

---

## Step 2: Create the application file

Inside the `codecrafthub` folder, create a file named:

```text
app.py
```

Paste the CodeCraftHub Flask application code into this file and save it.

Make sure the file is named exactly:

```text
app.py
```

It must not be named:

```text
app.py.txt
```

---

## Step 3: Create the requirements file

Create another file named:

```text
requirements.txt
```

Add the following line:

```text
Flask
```

Save the file.

---

## Step 4: Open the VS Code terminal

In VS Code, select:

```text
Terminal > New Terminal
```

Make sure the terminal is open inside the `codecrafthub` project folder.

You can check the files in the current folder.

### Windows

```bash
dir
```

### macOS or Linux

```bash
ls
```

You should see:

```text
app.py
requirements.txt
README.md
```

---

## Step 5: Create a virtual environment

A virtual environment keeps this project's Python packages separate from other projects.

### Windows

```bash
python -m venv venv
```

### macOS or Linux

```bash
python3 -m venv venv
```

This creates a folder named `venv`.

---

## Step 6: Activate the virtual environment

### Windows Command Prompt

```bash
venv\Scripts\activate
```

### Windows PowerShell

```powershell
venv\Scripts\Activate.ps1
```

If PowerShell displays a script execution error, run:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Then activate the virtual environment again:

```powershell
venv\Scripts\Activate.ps1
```

### macOS or Linux

```bash
source venv/bin/activate
```

When activation is successful, you should see `(venv)` at the start of your terminal prompt:

```text
(venv)
```

---

## Step 7: Install Flask

With the virtual environment activated, run:

```bash
pip install -r requirements.txt
```

If the command does not work, try:

```bash
python -m pip install -r requirements.txt
```

On macOS or Linux, you can also use:

```bash
python3 -m pip install -r requirements.txt
```

---

# Running the Application

Make sure your virtual environment is activated.

## Windows

```bash
python app.py
```

## macOS or Linux

```bash
python3 app.py
```

You should see output similar to:

```text
Using course data file: /path/to/codecrafthub/courses.json
 * Running on http://127.0.0.1:5000
```

The API is now running at:

```text
http://127.0.0.1:5000
```

Keep this terminal open while using the API.

Do not close the terminal running Flask.

The application automatically creates a file named:

```text
courses.json
```

If there are no courses, it contains:

```json
[]
```

---

# Testing the Application in a Browser

Open a browser and visit:

```text
http://127.0.0.1:5000/api/courses
```

If the application is working and no courses exist yet, you should see:

```json
[]
```

A browser can easily test `GET` requests.

Use `curl`, Postman, or Insomnia to test `POST`, `PUT`, and `DELETE` requests.

---

# API Overview

The base URL is:

```text
http://127.0.0.1:5000
```

All course endpoints begin with:

```text
/api/courses
```

## Endpoint summary

|
 Method 
|
 Endpoint 
|
 Description 
|
|
---
|
---
|
---
|
|
`POST`
|
`/api/courses`
|
 Create a course 
|
|
`GET`
|
`/api/courses`
|
 Get all courses 
|
|
`GET`
|
`/api/courses/<id>`
|
 Get one course 
|
|
`PUT`
|
`/api/courses/<id>`
|
 Update a course 
|
|
`DELETE`
|
`/api/courses/<id>`
|
 Delete a course 
|

Replace `<id>` with a real course ID, such as `1`.

---

# Course Data Format

A course looks like this:

```json
{
  "id": 1,
  "name": "Python Fundamentals",
  "description": "Learn the basics of Python programming.",
  "target_date": "2026-04-30",
  "status": "Not Started",
  "created_at": "2026-01-15T12:30:00Z"
}
```

## Course fields

|
 Field 
|
 Required in request? 
|
 Description 
|
|
---
|
---
|
---
|
|
`id`
|
 No 
|
 Automatically generated by the server 
|
|
`name`
|
 Yes 
|
 Course name 
|
|
`description`
|
 Yes 
|
 Course description 
|
|
`target_date`
|
 Yes 
|
 Date in 
`YYYY-MM-DD`
 format 
|
|
`status`
|
 Yes 
|
 Current course progress 
|
|
`created_at`
|
 No 
|
 Automatically generated timestamp 
|

Do not include `id` or `created_at` when creating a course. The server creates these fields automatically.

## Valid status values

The `status` value must be exactly one of the following:

```text
Not Started
In Progress
Completed
```

---

# API Endpoint Documentation

## 1. Create a Course

Creates a new course.

### Request

```text
POST /api/courses
```

### macOS, Linux, or Git Bash

```bash
curl -X POST http://127.0.0.1:5000/api/courses \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Python Fundamentals",
    "description": "Learn Python variables, functions, loops, and data structures.",
    "target_date": "2026-04-30",
    "status": "Not Started"
  }'
```

### Windows Command Prompt

```cmd
curl -X POST http://127.0.0.1:5000/api/courses ^
  -H "Content-Type: application/json" ^
  -d "{\"name\":\"Python Fundamentals\",\"description\":\"Learn Python variables, functions, loops, and data structures.\",\"target_date\":\"2026-04-30\",\"status\":\"Not Started\"}"
```

### Successful response

Status:

```text
201 Created
```

Example:

```json
{
  "id": 1,
  "name": "Python Fundamentals",
  "description": "Learn Python variables, functions, loops, and data structures.",
  "target_date": "2026-04-30",
  "status": "Not Started",
  "created_at": "2026-01-15T12:30:00Z"
}
```

The actual `id` and `created_at` values may be different.

---

## 2. Get All Courses

Returns every course.

### Request

```text
GET /api/courses
```

```bash
curl http://127.0.0.1:5000/api/courses
```

### Successful response

Status:

```text
200 OK
```

Example:

```json
[
  {
    "id": 1,
    "name": "Python Fundamentals",
    "description": "Learn Python variables, functions, loops, and data structures.",
    "target_date": "2026-04-30",
    "status": "Not Started",
    "created_at": "2026-01-15T12:30:00Z"
  }
]
```

If no courses exist, the response is:

```json
[]
```

---

## 3. Get One Course

Returns one course using its ID.

### Request

```text
GET /api/courses/<id>
```

Example for course ID `1`:

```bash
curl http://127.0.0.1:5000/api/courses/1
```

### Successful response

Status:

```text
200 OK
```

Example:

```json
{
  "id": 1,
  "name": "Python Fundamentals",
  "description": "Learn Python variables, functions, loops, and data structures.",
  "target_date": "2026-04-30",
  "status": "Not Started",
  "created_at": "2026-01-15T12:30:00Z"
}
```

---

## 4. Update a Course

Updates an existing course.

A `PUT` request requires all editable fields:

- `name`
- `description`
- `target_date`
- `status`

### Request

```text
PUT /api/courses/<id>
```

### macOS, Linux, or Git Bash

```bash
curl -X PUT http://127.0.0.1:5000/api/courses/1 \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Advanced Python",
    "description": "Learn object-oriented programming and advanced Python concepts.",
    "target_date": "2026-06-30",
    "status": "In Progress"
  }'
```

### Windows Command Prompt

```cmd
curl -X PUT http://127.0.0.1:5000/api/courses/1 ^
  -H "Content-Type: application/json" ^
  -d "{\"name\":\"Advanced Python\",\"description\":\"Learn object-oriented programming and advanced Python concepts.\",\"target_date\":\"2026-06-30\",\"status\":\"In Progress\"}"
```

### Successful response

Status:

```text
200 OK
```

Example:

```json
{
  "id": 1,
  "name": "Advanced Python",
  "description": "Learn object-oriented programming and advanced Python concepts.",
  "target_date": "2026-06-30",
  "status": "In Progress",
  "created_at": "2026-01-15T12:30:00Z"
}
```

The `id` and `created_at` values remain unchanged.

---

## 5. Delete a Course

Deletes a course using its ID.

### Request

```text
DELETE /api/courses/<id>
```

Example:

```bash
curl -X DELETE http://127.0.0.1:5000/api/courses/1
```

### Successful response

Status:

```text
200 OK
```

Example:

```json
{
  "message": "Course with ID 1 was deleted."
}
```

---

# Error Responses

## Missing required fields

Request:

```bash
curl -X POST http://127.0.0.1:5000/api/courses \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Incomplete Course"
  }'
```

Expected status:

```text
400 Bad Request
```

Example response:

```json
{
  "error": "Missing required field(s): description, target_date, status"
}
```

---

## Invalid status

Request:

```bash
curl -X POST http://127.0.0.1:5000/api/courses \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Invalid Status Course",
    "description": "This course has an invalid status.",
    "target_date": "2026-07-01",
    "status": "Started"
  }'
```

Expected status:

```text
400 Bad Request
```

Example response:

```json
{
  "error": "Invalid status. Status must be one of: 'Not Started', 'In Progress', or 'Completed'."
}
```

---

## Invalid target date

Dates must use the following format:

```text
YYYY-MM-DD
```

Request:

```bash
curl -X POST http://127.0.0.1:5000/api/courses \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Invalid Date Course",
    "description": "This course has an invalid date.",
    "target_date": "07-01-2026",
    "status": "Not Started"
  }'
```

Expected status:

```text
400 Bad Request
```

Example response:

```json
{
  "error": "The 'target_date' field must use YYYY-MM-DD format."
}
```

---

## Course not found

Request:

```bash
curl http://127.0.0.1:5000/api/courses/9999
```

Expected status:

```text
404 Not Found
```

Example response:

```json
{
  "error": "Course with ID 9999 was not found."
}
```

---

## Invalid JSON

Request:

```bash
curl -X POST http://127.0.0.1:5000/api/courses \
  -H "Content-Type: application/json" \
  -d '{"name": "Broken JSON"'
```

Expected status:

```text
400 Bad Request
```

Example response:

```json
{
  "error": "Request body must contain valid JSON."
}
```

---

# Testing Instructions

## Recommended testing order

Run the tests in this order:

1. Start the application.
2. Create a course.
3. Get all courses.
4. Get one course.
5. Update the course.
6. Delete the course.
7. Try to get the deleted course.
8. Test invalid input.

---

## Test 1: Create a course

```bash
curl -X POST http://127.0.0.1:5000/api/courses \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Flask REST APIs",
    "description": "Learn how to build REST APIs using Flask.",
    "target_date": "2026-05-31",
    "status": "Not Started"
  }'
```

Copy the returned `id`. You will use it in later requests.

---

## Test 2: Get all courses

```bash
curl http://127.0.0.1:5000/api/courses
```

---

## Test 3: Get one course

Replace `1` with the course ID returned by the create request:

```bash
curl http://127.0.0.1:5000/api/courses/1
```

---

## Test 4: Update a course

```bash
curl -X PUT http://127.0.0.1:5000/api/courses/1 \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Flask REST APIs",
    "description": "Build and test REST APIs using Flask.",
    "target_date": "2026-06-30",
    "status": "In Progress"
  }'
```

---

## Test 5: Delete a course

```bash
curl -X DELETE http://127.0.0.1:5000/api/courses/1
```

---

## Test 6: Confirm that the course was deleted

```bash
curl http://127.0.0.1:5000/api/courses/1
```

Expected result:

```text
404 Not Found
```

---

## Display HTTP status codes

Use `-i` with a curl command:

```bash
curl -i http://127.0.0.1:5000/api/courses
```

You can also display the status code at the end of the response:

```bash
curl -s -w "\nHTTP Status: %{http_code}\n" \
  http://127.0.0.1:5000/api/courses
```

---

# Testing with Postman

Postman is a graphical tool for testing APIs.

## Install Postman

Download Postman from:

```text
https://www.postman.com/downloads/
```

## Create a course with Postman

1. Open Postman.
2. Create a new request.
3. Select the `POST` method.
4. Enter this URL:

   ```text
   http://127.0.0.1:5000/api/courses
   ```

5. Select the **Body** tab.
6. Select **raw**.
7. Select **JSON**.
8. Enter this JSON:

   ```json
   {
     "name": "Python Fundamentals",
     "description": "Learn Python basics.",
     "target_date": "2026-04-30",
     "status": "Not Started"
   }
   ```

9. Click **Send**.

You should receive a response with status `201 Created`.

---

# HTTP Status Codes

|
 Status code 
|
 Meaning 
|
|
---:
|
---
|
|
`200`
|
 Request completed successfully 
|
|
`201`
|
 A course was created successfully 
|
|
`400`
|
 The request contains invalid data 
|
|
`404`
|
 The course or endpoint was not found 
|
|
`405`
|
 The HTTP method is not allowed 
|
|
`500`
|
 A server or file storage error occurred 
|

---

# Project Structure

```text
codecrafthub/
├── app.py
├── requirements.txt
├── README.md
├── courses.json
└── venv/
```

## `app.py`

This is the main Flask application.

It contains:

- Flask configuration
- API routes
- Request validation
- Course creation logic
- Course retrieval logic
- Course update logic
- Course deletion logic
- Error handling

## `requirements.txt`

This file lists the Python packages required by the application.

Example:

```text
Flask
```

## `README.md`

This documentation file explains:

- How to install the project
- How to run the project
- How to use the API
- How to test the API
- How to fix common problems

## `courses.json`

This file stores course information.

Example:

```json
[
  {
    "id": 1,
    "name": "Python Fundamentals",
    "description": "Learn Python basics.",
    "target_date": "2026-04-30",
    "status": "Not Started",
    "created_at": "2026-01-15T12:30:00Z"
  }
]
```

The application creates this file automatically if it does not exist.

## `venv/`

This folder contains the virtual environment for the project.

It stores the installed Python packages used by CodeCraftHub.

You usually do not need to edit anything inside this folder.

---

# Troubleshooting

## Python is not recognized

Try:

```bash
python3 --version
```

If Python is not installed, download it from:

```text
https://www.python.org/downloads/
```

Windows users should select:

```text
Add Python to PATH
```

during installation.

---

## Flask is not installed

If you see:

```text
ModuleNotFoundError: No module named 'flask'
```

Activate the virtual environment and run:

```bash
pip install -r requirements.txt
```

---

## The virtual environment will not activate

Make sure you are inside the project folder.

Check that the `venv` folder exists:

### Windows

```bash
dir
```

### macOS or Linux

```bash
ls
```

If it does not exist, create it again:

```bash
python -m venv venv
```

or:

```bash
python3 -m venv venv
```

---

## The application will not start

Check the following:

1. You are inside the `codecrafthub` folder.
2. The application file is named `app.py`.
3. Flask is installed.
4. The virtual environment is activated.
5. You are running the correct Python command.

Try:

```bash
python app.py
```

or:

```bash
python3 app.py
```

---

## The browser cannot connect

Make sure:

1. The Flask application is running.
2. The terminal running Flask is still open.
3. You are using the correct URL:

   ```text
   http://127.0.0.1:5000/api/courses
   ```

---

## Port 5000 is already in use

Open `app.py` and change:

```python
app.run(debug=True)
```

to:

```python
app.run(debug=True, port=5001)
```

Restart the application.

Use this new URL:

```text
http://127.0.0.1:5001/api/courses
```

---

## `courses.json` is missing

Start the application:

```bash
python app.py
```

The application should create the file automatically.

If necessary, create a file named `courses.json` manually and add:

```json
[]
```

---

## `courses.json` contains invalid JSON

Open `courses.json` and check that it contains valid JSON.

For an empty project, replace its contents with:

```json
[]
```

Save the file and restart the application.

---

## A request returns `400 Bad Request`

Check that:

- The request body contains valid JSON.
- The `Content-Type` header is included.
- All required fields are present.
- The date uses `YYYY-MM-DD`.
- The status is exactly one of:

  ```text
  Not Started
  In Progress
  Completed
  ```

---

## PowerShell does not recognize `curl`

Some versions of PowerShell treat `curl` differently.

Use:

```powershell
curl.exe http://127.0.0.1:5000/api/courses
```

You can also use PowerShell's built-in command:

```powershell
Invoke-RestMethod `
  -Method Get `
  -Uri http://127.0.0.1:5000/api/courses
```

---

# Starting the Project Again Later

After the project has been installed, follow these steps whenever you want to run it again.

## Step 1: Open a terminal

Move into the project folder:

```bash
cd path/to/codecrafthub
```

For example:

```bash
cd Documents/codecrafthub
```

## Step 2: Activate the virtual environment

### Windows

```bash
venv\Scripts\activate
```

### macOS or Linux

```bash
source venv/bin/activate
```

## Step 3: Start the application

### Windows

```bash
python app.py
```

### macOS or Linux

```bash
python3 app.py
```

Your existing courses remain saved in `courses.json`.

---

# Stopping the Application

Go to the terminal where Flask is running and press:

```text
Ctrl + C
```

---

# Future Improvements

Possible future improvements include:

- Add a web interface
- Add user accounts
- Add authentication
- Add course search
- Add filtering by status
- Add pagination
- Add automated tests with `pytest`
- Add API documentation with Swagger or OpenAPI
- Replace JSON storage with SQLite
- Replace JSON storage with PostgreSQL
- Deploy the API online

---

# License

This project is intended for educational purposes.

You may modify and extend it while learning Python, Flask, REST APIs, and web development.
