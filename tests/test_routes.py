from fastapi.testclient import TestClient
from grid_routes.app import app

client = TestClient(app)


def test_ready_and_one_cell():
    assert client.get("/statusz").json() == {"status": "ready"}
    response = client.post("/route", json={"rows": 1, "cols": 1, "start": [0, 0], "goal": [0, 0]})
    assert response.json() == {"reachable": True, "distance": 0, "path": [[0, 0]]}


def test_preferred_tie_and_blocked_grid():
    body = {"rows": 2, "cols": 2, "start": [0, 0], "goal": [1, 1]}
    assert client.post("/route", json=body).json()["path"] == [[0, 0], [0, 1], [1, 1]]
    result = client.post("/route", json={**body, "blocked": [[0, 1], [1, 0]]})
    assert result.json() == {"reachable": False, "distance": None, "path": []}


def test_bad_coordinate_and_wrong_json_type():
    body = {"rows": 2, "cols": 2, "start": [0, 0], "goal": [2, 1]}
    assert client.post("/route", json=body).status_code == 400
    assert client.post("/route", json={**body, "rows": True}).status_code == 422
