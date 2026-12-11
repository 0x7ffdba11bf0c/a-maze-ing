

def process_output(maze: list[list[int]],
                   path: list[tuple[int, int]],
                   start: tuple[int, int],
                   end: tuple[int, int]):
    res: str = ""
    dirs_bits: dict[tuple[int, int, str], int] = {
        (0, -1): 1,
        (1, 0):  2,
        (0, 1):  4,
        (-1, 0): 8
    }
    dirs: dict[tuple[int, int, str], int] = {
        (0, -1): "N",
        (1, 0):  "W",
        (0, 1):  "S",
        (-1, 0): "E"
    }
    height: int = len(maze)
    width: int = len(maze[0])

    for y in range(height):
        for x in range(width):
            current_cell: int = 0
            for (dx, dy), bit in dirs_bits.items():
                nx, ny = x + dx, y + dy
                inside = 0 <= nx < width and 0 <= ny < height
                if not inside or maze[ny][nx] in (1, 42):
                    current_cell += bit
            res += format(current_cell, "X")
        res += "\n"

    res += "\n"
    res += str(start)
    res += "\n"
    res += str(end)
    res += "\n"
    cp: tuple[int, int] = start
    for np in path:
        res += dirs[(np[0] - cp[0], np[1] - cp[1])]
        cp = np
    with open("output.txt", 'w') as file:
        file.write(res)
