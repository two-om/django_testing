import pytest
from rest_framework import status
from students.models import Course

@pytest.mark.django_db
def test_retrieve_course(api_client, course_factory):
    course = course_factory(name="Python")
    url = f'/api/v1/courses/{course.id}/'
    response = api_client.get(url)
    assert response.status_code == status.HTTP_200_OK
    assert response.data['name'] == "Python"

@pytest.mark.django_db
def test_list_courses(api_client, course_factory):
    course_factory(name="Course 1")
    course_factory(name="Course 2")
    response = api_client.get('/api/v1/courses/')
    assert response.status_code == status.HTTP_200_OK
    assert len(response.data) == 2

@pytest.mark.django_db
def test_filter_courses_by_id(api_client, course_factory):
    course1 = course_factory(name="First")
    course2 = course_factory(name="Second")
    response = api_client.get(f'/api/v1/courses/?id={course1.id}')
    assert response.status_code == status.HTTP_200_OK
    assert len(response.data) == 1
    assert response.data[0]['id'] == course1.id

@pytest.mark.django_db
def test_filter_courses_by_name(api_client, course_factory):
    course_factory(name="Python Course")
    course_factory(name="Django Course")
    response = api_client.get('/api/v1/courses/?name=Python Course')
    assert response.status_code == status.HTTP_200_OK
    assert len(response.data) == 1
    assert response.data[0]['name'] == "Python Course"

@pytest.mark.django_db
def test_create_course(api_client):
    data = {"name": "New Course"}
    response = api_client.post('/api/v1/courses/', data)
    assert response.status_code == status.HTTP_201_CREATED
    assert Course.objects.count() == 1
    assert Course.objects.first().name == "New Course"

@pytest.mark.django_db
def test_update_course(api_client, course_factory):
    course = course_factory(name="Old Name")
    url = f'/api/v1/courses/{course.id}/'
    data = {"name": "Updated Name"}
    response = api_client.patch(url, data)
    assert response.status_code == status.HTTP_200_OK
    course.refresh_from_db()
    assert course.name == "Updated Name"

@pytest.mark.django_db
def test_delete_course(api_client, course_factory):
    course = course_factory(name="To Delete")
    url = f'/api/v1/courses/{course.id}/'
    response = api_client.delete(url)
    assert response.status_code == status.HTTP_204_NO_CONTENT
    assert Course.objects.count() == 0