"""
CodeCraftHub - Simple Flask REST API

This application provides CRUD operations for courses and stores all data
in a local JSON file named courses.json.

Run the application with:

    python app.py
"""

from datetime import date, datetime, timezone
import json
from pathlib import Path

from flask import Flask, jsonify, request, send_file


# -----------------------------------------------------------------------------
# Application setup
# -----------------------------------------------------------------------------

app = Flask(__name__)

# Store courses.json in the same directory as this Python file.
DATA_FILE = Path(__file__).resolve().parent / "courses.json"

# These are the only valid course status values.
VALID_STATUSES = {
    "Not Started",
    "In Progress",
    "Completed",
}


# -----------------------------------------------------------------------------
# Custom exception for file-related errors
# -----------------------------------------------------------------------------

class StorageError(Exception):
    """Raised when the courses JSON file cannot be read or written."""


# -----------------------------------------------------------------------------
# File storage helper functions
# -----------------------------------------------------------------------------

def ensure_data_file():
    """
    Create courses.json automatically if it does not exist.

    The file starts with an empty JSON list because courses will be stored
    as a list of objects.
    """
    if not DATA_FILE.exists():
        try:
            with open(DATA_FILE, "w", encoding="utf-8") as file:
                json.dump([], file, indent=2)
        except OSError as error:
            raise StorageError(
                f"Could not create data file: {error}"
            ) from error


def load_courses():
    """
    Read and return all courses from courses.json.

    Returns:
        list: A list of course dictionaries.

    Raises:
        StorageError: If the file cannot be read or contains invalid JSON.
    """
    ensure_data_file()

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            courses = json.load(file)

        # Make sure the JSON file contains a list.
        if not isinstance(courses, list):
            raise StorageError(
                "The data file must contain a JSON list."
            )

        return courses

    except json.JSONDecodeError as error:
        raise StorageError(
            f"The data file contains invalid JSON: {error}"
        ) from error

    except OSError as error:
        raise StorageError(
            f"Could not read data file: {error}"
        ) from error


def save_courses(courses):
    """
    Save all courses to courses.json.

    Args:
        courses (list): The list of course dictionaries.

    Raises:
        StorageError: If the file cannot be written.
    """
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(courses, file, indent=2)
    except OSError as error:
        raise StorageError(
            f"Could not write data file: {error}"
        ) from error


# -----------------------------------------------------------------------------
# Validation and utility functions
# -----------------------------------------------------------------------------

def generate_course_id(courses):
    """
    Generate the next course ID.

    IDs begin at 1. The next ID is one greater than the current maximum ID.
    """
    if not courses:
        return 1

    existing_ids = [
        course.get("id", 0)
        for course in courses
        if isinstance(course.get("id", 0), int)
    ]

    return max(existing_ids, default=0) + 1


def get_current_timestamp():
    """
    Return the current UTC timestamp in ISO 8601 format.

    Example:
        2026-01-15T12:30:45.123456Z
    """
    return (
        datetime.now(timezone.utc)
        .isoformat()
        .replace("+00:00", "Z")
    )


def validate_course_data(data):
    """
    Validate the data supplied for a course.

    Args:
        data (dict): Request JSON data.

    Returns:
        str or None: An error message, or None if the data is valid.
    """
    if not isinstance(data, dict):
        return "Request body must contain a JSON object."

    required_fields = [
        "name",
        "description",
        "target_date",
        "status",
    ]

    # Check that all required fields exist.
    missing_fields = [
        field for field in required_fields
        if field not in data
    ]

    if missing_fields:
        return (
            "Missing required field(s): "
            + ", ".join(missing_fields)
        )

    # Name and description must contain non-empty text.
    if not isinstance(data["name"], str) or not data["name"].strip():
        return "The 'name' field is required and must not be empty."

    if (
        not isinstance(data["description"], str)
        or not data["description"].strip()
    ):
        return (
            "The 'description' field is required and must not be empty."
        )

    # Check that the status is one of the allowed values.
    if data["status"] not in VALID_STATUSES:
        return (
            "Invalid status. Status must be one of: "
            "'Not Started', 'In Progress', or 'Completed'."
        )

    # Check that target_date uses the YYYY-MM-DD format.
    target_date = data["target_date"]

    if not isinstance(target_date, str):
        return "The 'target_date' field must use YYYY-MM-DD format."

    try:
        # fromisoformat validates both the date and its calendar values.
        parsed_date = date.fromisoformat(target_date)

        # Ensure values such as 2026-1-5 are rejected.
        if parsed_date.strftime("%Y-%m-%d") != target_date:
            return (
                "The 'target_date' field must use YYYY-MM-DD format."
            )

    except ValueError:
        return (
            "The 'target_date' field must use YYYY-MM-DD format."
        )

    return None


def find_course(courses, course_id):
    """
    Find a course by its ID.

    Returns:
        dict or None: The matching course, if found.
    """
    for course in courses:
        if course.get("id") == course_id:
            return course

    return None


# -----------------------------------------------------------------------------
# API endpoints
# -----------------------------------------------------------------------------

@app.post("/api/courses")
def create_course():
    """
    Add a new course.

    Endpoint:
        POST /api/courses
    """
    data = request.get_json(silent=True)

    if data is None:
        return jsonify({
            "error": "Request body must contain valid JSON."
        }), 400

    validation_error = validate_course_data(data)

    if validation_error:
        return jsonify({
            "error": validation_error
        }), 400

    try:
        courses = load_courses()

        new_course = {
            "id": generate_course_id(courses),
            "name": data["name"].strip(),
            "description": data["description"].strip(),
            "target_date": data["target_date"],
            "status": data["status"],
            "created_at": get_current_timestamp(),
        }

        courses.append(new_course)
        save_courses(courses)

        return jsonify(new_course), 201

    except StorageError as error:
        return jsonify({
            "error": str(error)
        }), 500


@app.get("/api/courses")
def get_all_courses():
    """
    Get all courses.

    Endpoint:
        GET /api/courses
    """
    try:
        courses = load_courses()
        return jsonify(courses), 200

    except StorageError as error:
        return jsonify({
            "error": str(error)
        }), 500


@app.get("/api/courses/<int:course_id>")
def get_course(course_id):
    """
    Get one course by ID.

    Endpoint:
        GET /api/courses/<course_id>
    """
    try:
        courses = load_courses()
        course = find_course(courses, course_id)

        if course is None:
            return jsonify({
                "error": f"Course with ID {course_id} was not found."
            }), 404

        return jsonify(course), 200

    except StorageError as error:
        return jsonify({
            "error": str(error)
        }), 500

@app.route("/api/courses/stats", methods=["GET"])
def get_course_stats():
    """Return statistics about all courses."""
    courses = load_courses()

    status_counts = {
        "Not Started": 0,
        "In Progress": 0,
        "Completed": 0
    }

    for course in courses:
        status = course.get("status")

        if status in status_counts:
            status_counts[status] += 1

    return jsonify({
        "total_courses": len(courses),
        "courses_by_status": status_counts
    }), 200

@app.put("/api/courses/<int:course_id>")

def update_course(course_id):
    """
    Update an existing course.

    PUT replaces the editable course fields. The ID and created_at timestamp
    are preserved automatically.

    Endpoint:
        PUT /api/courses/<course_id>
    """
    data = request.get_json(silent=True)

    if data is None:
        return jsonify({
            "error": "Request body must contain valid JSON."
        }), 400

    validation_error = validate_course_data(data)

    if validation_error:
        return jsonify({
            "error": validation_error
        }), 400

    try:
        courses = load_courses()
        course = find_course(courses, course_id)

        if course is None:
            return jsonify({
                "error": f"Course with ID {course_id} was not found."
            }), 404

        # Update only the fields that users are allowed to change.
        course["name"] = data["name"].strip()
        course["description"] = data["description"].strip()
        course["target_date"] = data["target_date"]
        course["status"] = data["status"]

        save_courses(courses)

        return jsonify(course), 200

    except StorageError as error:
        return jsonify({
            "error": str(error)
        }), 500


@app.delete("/api/courses/<int:course_id>")
def delete_course(course_id):
    """
    Delete a course by ID.

    Endpoint:
        DELETE /api/courses/<course_id>
    """
    try:
        courses = load_courses()
        course = find_course(courses, course_id)

        if course is None:
            return jsonify({
                "error": f"Course with ID {course_id} was not found."
            }), 404

        courses.remove(course)
        save_courses(courses)

        return jsonify({
            "message": f"Course with ID {course_id} was deleted."
        }), 200

    except StorageError as error:
        return jsonify({
            "error": str(error)
        }), 500


# -----------------------------------------------------------------------------
# General Flask error handlers
# -----------------------------------------------------------------------------

@app.errorhandler(404)
def handle_404(error):
    """Return JSON instead of Flask's default HTML 404 response."""
    return jsonify({
        "error": "The requested endpoint was not found."
    }), 404


@app.errorhandler(405)
def handle_405(error):
    """Return JSON when an unsupported HTTP method is used."""
    return jsonify({
        "error": "The HTTP method is not allowed for this endpoint."
    }), 405


@app.errorhandler(500)
def handle_500(error):
    """Return a consistent JSON response for unexpected server errors."""
    return jsonify({
        "error": "An unexpected internal server error occurred."
    }), 500

@app.get("/")
def home():
    """Serve the web page."""
    return send_file(Path(__file__).resolve().parent / "index.html")

# -----------------------------------------------------------------------------
# Application startup
# -----------------------------------------------------------------------------

if __name__ == "__main__":
    # Create courses.json before starting the development server.
    try:
        ensure_data_file()
        print(f"Using course data file: {DATA_FILE}")
    except StorageError as error:
        print(f"Startup error: {error}")

    # debug=True automatically reloads the server when code changes.
    # Do not use debug=True in production.
    app.run(debug=True)