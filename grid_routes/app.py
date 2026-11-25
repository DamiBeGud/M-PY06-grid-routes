from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field, StrictInt

from .domain import shortest_route

Coordinate = tuple[StrictInt, StrictInt]


class GridRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    rows: StrictInt = Field(ge=1, le=30)
    cols: StrictInt = Field(ge=1, le=30)
    start: Coordinate
    goal: Coordinate
    blocked: list[Coordinate] = Field(default_factory=list, max_length=900)


app = FastAPI(title="Grid Routes")


@app.get("/statusz")
def status():
    return {"status": "ready"}


@app.post("/route")
def route(grid: GridRequest):
    try:
        return shortest_route(grid.rows, grid.cols, grid.start, grid.goal, grid.blocked)
    except ValueError as exc:
        raise HTTPException(400, str(exc)) from None
