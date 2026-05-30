import json
import os
import tempfile
import pytest

# Import the Flask app module
import app as app_module


@pytest.fixture
def client():
    """
    Create a Flask test client and use a temporary courses.json file
    so the tests do not change your real project data.
    """
    fd, temp_path = tempfile.mkstemp(suffix='.json')
    os.close(fd)

    # Start each test with an empty JSON list
    with open(temp_path, 'w', encoding='utf-8') as file:
        json.dump([], file)

    original_data_file = app_module.DATA_FILE
    app_module.DATA_FILE = temp_path
    app_module.app.config['TESTING'] = True

    with app_module.app.test_client() as client:
        yield client

    app_module.DATA_FILE = original_data_file
    if os.path.exists(temp_path):
        os.remove(temp_path)


def test_post_course_success(client):
    payload = {
        'name': 'Flask REST API Basics',
        'description': 'Learn CRUD with Flask',
        'target_date': '2026-06-30',
        'status': 'In Progress'
    }

    response = client.post('/api/courses', json=payload)
    data = response.get_json()

    assert response.status_code == 201
    assert data['message'] == 'Course added successfully.'
    assert data['course']['id'] == 1
    assert data['course']['name'] == payload['name']
    assert data['course']['description'] == payload['description']
    assert data['course']['target_date'] == payload['target_date']
    assert data['course']['status'] == payload['status']
    assert 'created_at' in data['course']


def test_get_all_courses_success(client):
    payload = {
        'name': 'Python Testing',
        'description': 'Learn pytest basics',
        'target_date': '2026-07-10',
        'status': 'Not Started'
    }
    client.post('/api/courses', json=payload)

    response = client.get('/api/courses')
    data = response.get_json()

    assert response.status_code == 200
    assert isinstance(data, list)
    assert len(data) == 1
    assert data[0]['name'] == 'Python Testing'


def test_get_course_by_id_success(client):
    payload = {
        'name': 'Flask Routing',
        'description': 'Learn route parameters',
        'target_date': '2026-06-20',
        'status': 'In Progress'
    }
    client.post('/api/courses', json=payload)

    response = client.get('/api/courses/1')
    data = response.get_json()

    assert response.status_code == 200
    assert data['id'] == 1
    assert data['name'] == 'Flask Routing'


def test_put_course_success(client):
    create_payload = {
        'name': 'Old Name',
        'description': 'Old description',
        'target_date': '2026-06-01',
        'status': 'Not Started'
    }
    client.post('/api/courses', json=create_payload)

    update_payload = {
        'name': 'New Name',
        'description': 'Updated description',
        'target_date': '2026-08-01',
        'status': 'Completed'
    }

    response = client.put('/api/courses/1', json=update_payload)
    data = response.get_json()

    assert response.status_code == 200
    assert data['message'] == 'Course updated successfully.'
    assert data['course']['id'] == 1
    assert data['course']['name'] == 'New Name'
    assert data['course']['description'] == 'Updated description'
    assert data['course']['target_date'] == '2026-08-01'
    assert data['course']['status'] == 'Completed'


def test_delete_course_success(client):
    payload = {
        'name': 'Delete Me',
        'description': 'This course will be deleted',
        'target_date': '2026-09-01',
        'status': 'Not Started'
    }
    client.post('/api/courses', json=payload)

    response = client.delete('/api/courses/1')
    data = response.get_json()

    assert response.status_code == 200
    assert data['message'] == 'Course with id 1 deleted successfully.'

    follow_up = client.get('/api/courses/1')
    assert follow_up.status_code == 404


def test_post_missing_required_fields(client):
    payload = {
        'name': 'Incomplete Course'
    }

    response = client.post('/api/courses', json=payload)
    data = response.get_json()

    assert response.status_code == 400
    assert 'errors' in data
    assert "'description' is required." in data['errors']
    assert "'target_date' is required." in data['errors']
    assert "'status' is required." in data['errors']


def test_post_invalid_status(client):
    payload = {
        'name': 'Bad Status',
        'description': 'Testing invalid status',
        'target_date': '2026-06-30',
        'status': 'Paused'
    }

    response = client.post('/api/courses', json=payload)
    data = response.get_json()

    assert response.status_code == 400
    assert 'errors' in data
    assert 'Invalid status.' in data['errors'][0]


def test_post_invalid_date_format(client):
    payload = {
        'name': 'Bad Date',
        'description': 'Testing invalid date format',
        'target_date': '30-06-2026',
        'status': 'Not Started'
    }

    response = client.post('/api/courses', json=payload)
    data = response.get_json()

    assert response.status_code == 400
    assert 'errors' in data
    assert 'Invalid target_date. Use format YYYY-MM-DD.' in data['errors']


def test_get_course_not_found(client):
    response = client.get('/api/courses/999')
    data = response.get_json()

    assert response.status_code == 404
    assert data['error'] == 'Course with id 999 not found.'


def test_put_course_not_found(client):
    payload = {
        'name': 'Ghost Course',
        'description': 'Trying to update missing record',
        'target_date': '2026-08-01',
        'status': 'In Progress'
    }

    response = client.put('/api/courses/999', json=payload)
    data = response.get_json()

    assert response.status_code == 404
    assert data['error'] == 'Course with id 999 not found.'


def test_delete_course_not_found(client):
    response = client.delete('/api/courses/999')
    data = response.get_json()

    assert response.status_code == 404
    assert data['error'] == 'Course with id 999 not found.'


def test_post_invalid_json_body(client):
    response = client.post(
        '/api/courses',
        data='{"name": "Broken JSON", "description": "Missing quote}',
        content_type='application/json'
    )

    # Depending on Flask configuration, invalid JSON may return 400 or 500.
    # This assertion matches the intended beginner-friendly API behavior.
    assert response.status_code in (400, 500)



def test_auto_increment_id(client):
    first_payload = {
        'name': 'Course One',
        'description': 'First course',
        'target_date': '2026-06-01',
        'status': 'Not Started'
    }
    second_payload = {
        'name': 'Course Two',
        'description': 'Second course',
        'target_date': '2026-06-02',
        'status': 'In Progress'
    }

    first_response = client.post('/api/courses', json=first_payload)
    second_response = client.post('/api/courses', json=second_payload)

    first_data = first_response.get_json()
    second_data = second_response.get_json()

    assert first_data['course']['id'] == 1
    assert second_data['course']['id'] == 2
