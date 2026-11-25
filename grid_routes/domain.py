from collections import deque

DIRECTIONS = ((0, 1), (1, 0), (0, -1), (-1, 0))


def shortest_route(rows, cols, start, goal, blocked):
    def inside(point):
        return 0 <= point[0] < rows and 0 <= point[1] < cols

    if not all(inside(point) for point in (start, goal, *blocked)):
        raise ValueError("coordinate_outside_grid")
    blocked = set(blocked)
    if start in blocked or goal in blocked:
        raise ValueError("blocked_endpoint")

    pending = deque([start])
    parents = {start: None}
    while pending:
        point = pending.popleft()
        if point == goal:
            path = []
            while point is not None:
                path.append(point)
                point = parents[point]
            return {"reachable": True, "distance": len(path) - 1, "path": path[::-1]}
        for delta_row, delta_col in DIRECTIONS:
            neighbor = (point[0] + delta_row, point[1] + delta_col)
            if inside(neighbor) and neighbor not in blocked and neighbor not in parents:
                parents[neighbor] = point
                pending.append(neighbor)
    return {"reachable": False, "distance": None, "path": []}
