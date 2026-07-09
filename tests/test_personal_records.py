from datetime import date


def test_first_run_sets_all_prs(client):
    response = client.post("/runs", json={
        "distance_km": 5.0,
        "duration_minutes": 30.0,
        "date": str(date.today()),
    })
    assert response.status_code == 201
    data = response.json()
    # First run should set all three records
    assert len(data["new_records"]) == 3


def test_slower_run_sets_no_prs(client):
    # First run sets the baseline
    client.post("/runs", json={
        "distance_km": 10.0,
        "duration_minutes": 50.0,
        "date": str(date.today()),
    })
    # Second run is slower and shorter
    response = client.post("/runs", json={
        "distance_km": 3.0,
        "duration_minutes": 25.0,
        "date": str(date.today()),
    })
    data = response.json()
    assert len(data["new_records"]) == 0


def test_faster_run_updates_pace_pr(client):
    # Baseline run: 5 km in 30 min = 6.0 min/km
    client.post("/runs", json={
        "distance_km": 5.0,
        "duration_minutes": 30.0,
        "date": str(date.today()),
    })
    # Faster run: 5 km in 20 min = 4.0 min/km
    response = client.post("/runs", json={
        "distance_km": 5.0,
        "duration_minutes": 20.0,
        "date": str(date.today()),
    })
    data = response.json()
    assert "Fastest Pace: 4.0" in data["new_records"]