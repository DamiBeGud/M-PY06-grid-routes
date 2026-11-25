# Grid Routes

Finds a shortest orthogonal route through a bounded grid, without external services. Install with `python -m pip install -r requirements.txt` and test with `python -m pytest`. Start `uvicorn grid_routes.app:app --host 0.0.0.0 --port 8206`.

`GET /statusz` is the readiness endpoint. `POST /route` takes `rows`, `cols`, zero-indexed `[row,column]` `start` and `goal`, and optional `blocked` coordinates. The search orders neighbors right, down, left and up to break ties. The response contains `reachable`, `distance`, and `path`.

AI-assisted benchmark source. Tests use FastAPI's in-process client.
