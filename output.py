def process_output(maze: list[list[int]],
                   path: list[tuple[int, int]],
                   start: tuple[int, int],
                   end: tuple[int, int]):
    dirs: dict[tuple[int, int], tuple[str, int]] = {
        (0, -1): ("N", 1),
        (1, 0): ("E", 2),
        (0, 1): ("S", 4),
        (-1, 0): ("W", 8),
    }
    rows: int = (len(maze) - 1) // 2
    cols: int = (len(maze[0]) - 1) // 2

    lines: list[str] = []
    for cy in range(rows):
        line = ""
        for cx in range(cols):
            x, y = 2 * cx + 1, 2 * cy + 1
            value = 0
            for (dx, dy), (_, bit) in dirs.items():
                if maze[y + dy][x + dx] in (1, 42):
                    value += bit
            line += format(value, "X")
        lines.append(line)

    full = [start, *path, end][::2]
    moves = ""
    for a, b in zip(full, full[1:]):
        moves += dirs[((b[0] - a[0]) // 2, (b[1] - a[1]) // 2)][0]

    res = "\n".join(lines) + "\n\n"
    res += f"{(start[0] - 1) // 2},{(start[1] - 1) // 2}\n"
    res += f"{(end[0] - 1) // 2},{(end[1] - 1) // 2}\n"
    res += moves + "\n"
    with open("output.txt", "w") as file:
        file.write(res)
