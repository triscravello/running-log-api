from datetime import date


def test_create_run(client):
    # POST a new run and verify 201 response with correct data
    response = client.post("/runs", json={
        "distance_km": 5.0,
        "duration_minutes": 30.0,
        "date": str(date.today()),
        "notes": "Morning run",
    })
    assert response.status_code == 201
    data = response.json()
    assert data["distance_km"] == 5.0
    assert data["pace_min_per_km"] == 6.0
    assert data["notes"] == "Morning run"


def test_create_run_invalid_distance(client):
    # Negative distance should trigger Pydantic validation error
    response = client.post("/runs", json={
        "distance_km": -1.0,
        "duration_minutes": 30.0,
        "date": str(date.today()),
    })
    assert response.status_code == 422


def test_list_runs(client):
    # Create a run, then verify it appears in the list
    client.post("/runs", json={
        "distance_km": 5.0,
        "duration_minutes": 30.0,
        "date": str(date.today()),
    })
    response = client.get("/runs")
    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_run(client):
    # Create a run, then fetch it by ID
    create_response = client.post("/runs", json={
        "distance_km": 8.0,
        "duration_minutes": 44.0,
        "date": str(date.today()),
    })
    run_id = create_response.json()["id"]
    response = client.get(f"/runs/{run_id}")
    assert response.status_code == 200
    assert response.json()["distance_km"] == 8.0


def test_get_run_not_found(client):
    # Fetching a non-existent ID should return 404
    response = client.get("/runs/999")
    assert response.status_code == 404


def test_delete_run(client):
    # Create a run, then delete it
    create_response = client.post("/runs", json={
        "distance_km": 3.0,
        "duration_minutes": 18.0,
        "date": str(date.today()),
    })
    run_id = create_response.json()["id"]
    response = client.delete(f"/runs/{run_id}")
    assert response.status_code == 204


def test_weekly_summary(client):
    # Create a run for today, then verify the weekly summary
    client.post("/runs", json={
        "distance_km": 5.0,
        "duration_minutes": 30.0,
        "date": str(date.today()),
    })
    response = client.get("/runs/weekly-summary")
    assert response.status_code == 200
    data = response.json()
    assert data["total_runs"] == 1
    assert data["total_distance_km"] == 5.0