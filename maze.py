from collections import deque


class MazeManager:
    current_maze: list[list[int]]

    def __init__(self, maze: list[list[int]]):
        self.current_maze = maze

    def is_walkable(self, cell: int) -> bool:
        return cell in [0, 2, 3]

    def solve(self, start: tuple[int, int],
              end: tuple[int, int]) -> list[tuple[int, int]]:
        """
        Maze solver
        Solve self.current_maze and return the shortest path if finded,
        return an empty list if not
        The path returned exclude start and end
        """
        rows, cols = len(self.current_maze), len(self.current_maze[0])
        parent: dict[tuple[int, int], tuple[int, int] | None] = {start: None}
        queue: deque[tuple[int, int]] = deque([start])
        while queue:
            x, y = queue.popleft()
            if (x, y) == end:
                break
            for dx, dy in ((-1, 0), (0, -1), (1, 0), (0, 1)):
                nx, ny = x + dx, y + dy
                if (0 <= nx < cols and 0 <= ny < rows
                        and self.is_walkable(self.current_maze[ny][nx])
                        and (nx, ny) not in parent):
                    parent[(nx, ny)] = x, y
                    queue.append((nx, ny))
        if end not in parent:
            return []
        path: list[tuple[int, int]] = []
        cell: tuple[int, int] | None = end
        while cell is not None:
            if cell not in (start, end):
                path.append(cell)
            cell = parent[cell]
        path.reverse()
        return path
