from flask import Flask, request, jsonify
import json
import os
from datetime import datetime

app = Flask(__name__)

# Name of the JSON file used to store course data
DATA_FILE = "courses.json"

# Allowed status values for each course
ALLOWED_STATUSES = ["Not Started", "In Progress", "Completed"]


# ---------------------------------------------------
# Helper functions
# ---------------------------------------------------

def ensure_data_file_exists():
    """
    Create courses.json automatically if it does not exist.
    The file will start as an empty list because we are storing
    multiple course objects inside a JSON array.
    """
    if not os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "w", encoding="utf-8") as file:
                json.dump([], file, indent=4)
        except OSError as error:
            raise OSError(f"Could not create data file: {error}")


def load_courses():
    """
    Read all courses from the JSON file.
    Returns a Python list.

    Raises:
        OSError: If the file cannot be opened or read
        ValueError: If the JSON content is invalid
    """
    try:
        ensure_data_file_exists()

        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

            # Make sure the JSON file contains a list
            if not isinstance(data, list):
                raise ValueError("Data file format is invalid. Expected a list of courses.")

            return data

    except json.JSONDecodeError as error:
        raise ValueError(f"Invalid JSON format in {DATA_FILE}: {error}")
    except OSError as error:
        raise OSError(f"Error reading {DATA_FILE}: {error}")


def save_courses(courses):
    """
    Save the full course list back to the JSON file.

    Raises:
        OSError: If the file cannot be written
    """
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(courses, file, indent=4)
    except OSError as error:
        raise OSError(f"Error writing to {DATA_FILE}: {error}")


def validate_date(date_text):
    """
    Check whether the date is in YYYY-MM-DD format.

    Returns:
        True if valid, otherwise False
    """
    try:
        datetime.strptime(date_text, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def validate_course_data(data, is_update=False):
    """
    Validate incoming course data.

    Parameters:
        data: JSON data sent by the client
        is_update: False for POST, True for PUT

    Returns:
        A list of validation error messages
    """
    errors = []

    required_fields = ["name", "description", "target_date", "status"]

    # For POST and full PUT updates, all required fields must be present
    if not is_update:
        for field in required_fields:
            if field not in data or str(data[field]).strip() == "":
                errors.append(f"'{field}' is required.")

    # For PUT update, also require all main fields
    if is_update:
        for field in required_fields:
            if field not in data or str(data[field]).strip() == "":
                errors.append(f"'{field}' is required.")

    # Validate status if provided
    if "status" in data and data["status"] not in ALLOWED_STATUSES:
        errors.append(
            f"Invalid status. Allowed values are: {', '.join(ALLOWED_STATUSES)}."
        )

    # Validate target_date if provided
    if "target_date" in data and not validate_date(str(data["target_date"])):
        errors.append("Invalid target_date. Use format YYYY-MM-DD.")

    return errors


def get_next_id(courses):
    """
    Generate the next course ID.
    IDs start from 1 and increase by 1.

    If the file is empty, start at 1.
    """
    if not courses:
        return 1
    return max(course["id"] for course in courses) + 1


def find_course_by_id(courses, course_id):
    """
    Find a single course by ID.
    Returns the course object if found, otherwise None.
    """
    for course in courses:
        if course["id"] == course_id:
            return course
    return None


# ---------------------------------------------------
# Error handlers
# ---------------------------------------------------

@app.errorhandler(404)
def not_found(error):
    """
    Return JSON instead of Flask's default HTML for 404 errors.
    """
    return jsonify({"error": "Resource not found"}), 404


@app.errorhandler(500)
def internal_error(error):
    """
    Return JSON instead of Flask's default HTML for 500 errors.
    """
    return jsonify({"error": "Internal server error"}), 500


# ---------------------------------------------------
# API routes
# ---------------------------------------------------

@app.route("/api/courses", methods=["POST"])
def add_course():
    """
    POST /api/courses
    Add a new course
    """
    try:
        data = request.get_json()

        # Make sure the request body contains valid JSON
        if data is None:
            return jsonify({"error": "Request body must be valid JSON."}), 400

        # Validate incoming data
        errors = validate_course_data(data)
        if errors:
            return jsonify({"errors": errors}), 400

        courses = load_courses()

        # Create the new course object
        new_course = {
            "id": get_next_id(courses),
            "name": data["name"].strip(),
            "description": data["description"].strip(),
            "target_date": data["target_date"],
            "status": data["status"],
            "created_at": datetime.utcnow().isoformat() + "Z"
        }

        courses.append(new_course)
        save_courses(courses)

        return jsonify({
            "message": "Course added successfully.",
            "course": new_course
        }), 201

    except (OSError, ValueError) as error:
        return jsonify({"error": str(error)}), 500
    except Exception as error:
        return jsonify({"error": f"Unexpected error: {error}"}), 500


@app.route("/api/courses", methods=["GET"])
def get_all_courses():
    """
    GET /api/courses
    Return all courses
    """
    try:
        courses = load_courses()
        return jsonify(courses), 200

    except (OSError, ValueError) as error:
        return jsonify({"error": str(error)}), 500
    except Exception as error:
        return jsonify({"error": f"Unexpected error: {error}"}), 500


@app.route("/api/courses/<int:course_id>", methods=["GET"])
def get_course(course_id):
    """
    GET /api/courses/<course_id>
    Return one specific course
    """
    try:
        courses = load_courses()
        course = find_course_by_id(courses, course_id)

        if not course:
            return jsonify({"error": f"Course with id {course_id} not found."}), 404

        return jsonify(course), 200

    except (OSError, ValueError) as error:
        return jsonify({"error": str(error)}), 500
    except Exception as error:
        return jsonify({"error": f"Unexpected error: {error}"}), 500


@app.route("/api/courses/<int:course_id>", methods=["PUT"])
def update_course(course_id):
    """
    PUT /api/courses/<course_id>
    Replace an existing course with new data
    """
    try:
        data = request.get_json()

        if data is None:
            return jsonify({"error": "Request body must be valid JSON."}), 400

        # PUT is usually treated as a full update, so all required fields are expected
        errors = validate_course_data(data, is_update=True)
        if errors:
            return jsonify({"errors": errors}), 400

        courses = load_courses()
        course = find_course_by_id(courses, course_id)

        if not course:
            return jsonify({"error": f"Course with id {course_id} not found."}), 404

        # Keep created_at unchanged, replace the editable fields
        course["name"] = data["name"].strip()
        course["description"] = data["description"].strip()
        course["target_date"] = data["target_date"]
        course["status"] = data["status"]

        save_courses(courses)

        return jsonify({
            "message": "Course updated successfully.",
            "course": course
        }), 200

    except (OSError, ValueError) as error:
        return jsonify({"error": str(error)}), 500
    except Exception as error:
        return jsonify({"error": f"Unexpected error: {error}"}), 500


@app.route("/api/courses/<int:course_id>", methods=["DELETE"])
def delete_course(course_id):
    """
    DELETE /api/courses/<course_id>
    Delete a course by ID
    """
    try:
        courses = load_courses()
        course = find_course_by_id(courses, course_id)

        if not course:
            return jsonify({"error": f"Course with id {course_id} not found."}), 404

        courses.remove(course)
        save_courses(courses)

        return jsonify({
            "message": f"Course with id {course_id} deleted successfully."
        }), 200

    except (OSError, ValueError) as error:
        return jsonify({"error": str(error)}), 500
    except Exception as error:
        return jsonify({"error": f"Unexpected error: {error}"}), 500


# ---------------------------------------------------
# Run the Flask app
# ---------------------------------------------------

if __name__ == "__main__":
    # Ensure the JSON file exists before starting the app
    try:
        ensure_data_file_exists()
    except OSError as error:
        print(f"Startup error: {error}")

    app.run(debug=True)