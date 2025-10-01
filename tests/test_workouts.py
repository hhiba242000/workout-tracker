from fastapi import status


def test_list_exercises(client):
    """Test listing exercises (no auth required)."""
    response = client.get("/api/v1/exercises/")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert "exercises" in data
    assert "total" in data


def test_create_workout_plan(client, auth_headers):
    """Test creating a workout plan."""
    response = client.post(
        "/api/v1/workout-plans/",
        headers=auth_headers,
        json={
            "name": "Test Workout",
            "description": "A test workout plan",
        },
    )
    
    # Debug output
    if response.status_code != status.HTTP_201_CREATED:
        print(f"Create workout plan failed: {response.json()}")
    
    assert response.status_code == status.HTTP_201_CREATED
    data = response.json()
    assert data["name"] == "Test Workout"
    assert "id" in data


def test_list_workout_plans(client, auth_headers):
    """Test listing workout plans."""
    # Create a workout plan first
    client.post(
        "/api/v1/workout-plans/",
        headers=auth_headers,
        json={"name": "Plan 1", "description": "Test"},
    )
    
    response = client.get("/api/v1/workout-plans/", headers=auth_headers)
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["total"] >= 1
    assert len(data["workout_plans"]) >= 1


def test_create_workout_plan_unauthorized(client):
    """Test creating workout plan without authentication."""
    response = client.post(
        "/api/v1/workout-plans/",
        json={"name": "Test", "description": "Test"},
    )
    assert response.status_code == status.HTTP_401_UNAUTHORIZED


def test_get_workout_plan(client, auth_headers):
    """Test getting a specific workout plan."""
    # Create a workout plan
    create_response = client.post(
        "/api/v1/workout-plans/",
        headers=auth_headers,
        json={"name": "Test Plan", "description": "Test"},
    )
    plan_id = create_response.json()["id"]
    
    # Get the workout plan
    response = client.get(f"/api/v1/workout-plans/{plan_id}", headers=auth_headers)
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["id"] == plan_id
    assert data["name"] == "Test Plan"