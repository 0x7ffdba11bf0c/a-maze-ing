from typing import Any
from color import Color
from mlx import Mlx
from maze import MazeManager


class Window:
    w: Any
    mlx_ptr: Any
    win_ptr: Any
    width: int
    height: int
    colors: list[int]
    path_colors: list[int]
    color_index: int
    maze_manager: MazeManager
    path_showed: bool
    path: list[tuple[int, int]] | None
    start: tuple[int, int]
    end: tuple[int, int]
    start_color: int
    end_color: int
    ft_colors: list[int]

    class MazeInfo:
        def __init__(self, x: int, y: int, size: int, thickness: int) -> None:
            self.x = x
            self.y = y
            self.size = size
            self.thickness = thickness
    maze_info: MazeInfo

    def __init__(self, width: int, height: int, window_name: str,
                 start: tuple[int, int], end: tuple[int, int],
                 x: int, y: int, size: int, thickness: int,
                 maze: list[list[int]]) -> None:
        #  Window vars
        self.width = width
        self.height = height
        self.w = Mlx()
        self.mlx_ptr = self.w.mlx_init()
        self.win_ptr = self.w.mlx_new_window(self.mlx_ptr, width, height,
                                             window_name)

        #  Window Event
        self.w.mlx_hook(self.win_ptr, 33, 0, self.on_close, None)
        self.w.mlx_key_hook(self.win_ptr, self.on_key, None)

        # Maze infos
        self.maze_manager = MazeManager(maze)
        self.maze_info = self.MazeInfo(x, y, size, thickness)
        self.start = start
        self.end = end

        #  Path
        self.path_showed = False
        self.path = None

        #  Colors
        self.color_index = 0
        self.colors = [Color.WHITE, Color.RED, Color.BLUE, Color.GREEN]
        self.start_color = Color.rgb(200, 100, 0)
        self.end_color = Color.rgb(150, 200, 0)
        self.ft_colors = [Color.rgb(100, 100, 100), Color.rgb(100, 0, 0),
                          Color.rgb(0, 0, 100), Color.rgb(0, 100, 0)]

    def run(self) -> tuple[list[list[int]], list[tuple[int, int]]]:
        self.w.mlx_loop(self.mlx_ptr)
        if self.path is None:
            self.path = self.maze_manager.solve(self.start,
                                                self.end)
        return (self.maze_manager.current_maze, self.path)

    def _swap_rb(self, color: int) -> int:
        alpha = color & 0xFF000000
        red = (color >> 16) & 0xFF
        green = (color >> 8) & 0xFF
        blue = color & 0xFF
        return alpha | (blue << 16) | (green << 8) | red

    def draw_text(self, x: int, y: int, color: int, text: str) -> None:
        self.w.mlx_string_put(self.mlx_ptr, self.win_ptr, x, y,
                              self._swap_rb(color), text)

    def draw_rect(self, start_x: int, start_y: int, width: int, height: int,
                  color: int) -> None:
        for y in range(start_y, start_y + height):
            for x in range(start_x, start_x + width):
                self.w.mlx_pixel_put(self.mlx_ptr, self.win_ptr, x, y, color)

    def draw_outline(self, x: int, y: int, size: int, thickness: int,
                     color: int) -> None:
        self.maze_info = self.MazeInfo(x, y, size, thickness)
        inputs: str = "1: regen      2: path      3: color      4: quit"
        self.draw_text(50, 465, color, inputs)

    def _get_border_width(self, thickness: int, size: int) -> int:
        return size - 2 * thickness

    def _edge(self, i: int, cell: int, wall: int) -> int:
        return (i + 1) // 2 * wall + (i // 2) * cell

    def _cell_size(self, rows: int, cols: int) -> int:
        info = self.maze_info
        nx, ny = cols // 2, rows // 2
        w = (info.size - (nx + 1) * info.thickness) // nx
        h = (info.size - (ny + 1) * info.thickness) // ny
        return min(w, h)

    def _cell_rect(self, x: int, y: int, rows: int,
                   cols: int) -> tuple[int, int, int, int]:
        info = self.maze_info
        wall = info.thickness
        cell = self._cell_size(rows, cols)
        total_w = (cols // 2) * cell + (cols // 2 + 1) * wall
        total_h = (rows // 2) * cell + (rows // 2 + 1) * wall
        ox = info.x + (info.size - total_w) // 2
        oy = info.y + (info.size - total_h) // 2
        left = ox + self._edge(x, cell, wall)
        right = ox + self._edge(x + 1, cell, wall)
        top = oy + self._edge(y, cell, wall)
        bottom = oy + self._edge(y + 1, cell, wall)
        return left, top, right - left, bottom - top

    def _center(self, x: int, y: int) -> tuple[int, int]:
        maze = self.maze_manager.current_maze
        left, top, w, h = self._cell_rect(x, y, len(maze), len(maze[0]))
        return left + w // 2, top + h // 2

    def draw_maze(self, maze: list[list[int]], color: int) -> None:
        rows, cols = len(maze), len(maze[0])
        for y in range(rows):
            for x in range(cols):
                if maze[y][x] == 1:
                    self.draw_rect(*self._cell_rect(x, y, rows, cols), color)
                elif maze[y][x] == 2:
                    self._draw_marker(x, y, self.start_color)
                elif maze[y][x] == 3:
                    self._draw_marker(x, y, self.end_color)
                elif maze[y][x] == 42:
                    fill = (color if self._is_42_edge(maze, x, y)
                            else self.get_path_color())
                    self.draw_rect(*self._cell_rect(x, y, rows, cols), fill)

    def on_close(self, param: Any) -> None:
        self.w.mlx_loop_exit(self.mlx_ptr)

    def get_color(self) -> int:
        return self.colors[self.color_index]

    def get_path_color(self) -> int:
        return self.ft_colors[self.color_index]

    def next_color(self) -> None:
        self.color_index = (self.color_index + 1) % len(self.colors)

    def _draw_marker(self, x: int, y: int, color: int) -> None:
        maze = self.maze_manager.current_maze
        left, top, w, h = self._cell_rect(x, y, len(maze), len(maze[0]))
        inset = max(1, min(w, h) // 4)
        self.draw_rect(left + inset, top + inset,
                       w - 2 * inset, h - 2 * inset, color)

    def _is_42_edge(self, maze: list[list[int]], x: int, y: int) -> bool:
        rows, cols = len(maze), len(maze[0])
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                nx, ny = x + dx, y + dy
                if not (0 <= nx < cols and 0 <= ny < rows):
                    return True
                if maze[ny][nx] != 42:
                    return True
        return False

    def draw_path(self, path: list[tuple[int, int]]) -> None:
        if not path:
            return
        color = self.get_path_color() if self.path_showed else Color.BLACK
        half = 3
        full = [self.start, *path, self.end]
        for a, b in zip(full, full[1:]):
            x1, y1 = self._center(*a)
            x2, y2 = self._center(*b)
            self.draw_rect(min(x1, x2) - half, min(y1, y2) - half,
                           abs(x2 - x1) + 2 * half, abs(y2 - y1) + 2 * half,
                           color)
        self.draw_start_and_end()

    def draw_start_and_end(self) -> None:
        cells: list[tuple[int, int, int]] = [(*self.start, self.start_color),
                                             (*self.end, self.end_color)]
        for x, y, color in cells:
            self._draw_marker(x, y, color)

    def draw_all(self) -> None:
        self.draw_outline(self.maze_info.x, self.maze_info.y,
                          self.maze_info.size, self.maze_info.thickness,
                          self.get_color())
        self.draw_maze(self.maze_manager.current_maze,
                       self.get_color())
        if self.path_showed:
            self.draw_path(self.path)

    def on_key(self, keycode: int, param: Any) -> None:
        if keycode == 49:
            print("1")
            self.path = None
            self.path_showed = False
            #  maze_manager.generate_maze()
        elif keycode == 50:
            if self.path is None:
                self.path = self.maze_manager.solve(self.start,
                                                    self.end)
            self.path_showed = not self.path_showed
            self.draw_path(self.path)
        elif keycode == 51:
            self.w.mlx_clear_window(self.mlx_ptr, self.win_ptr)
            self.next_color()
            self.draw_all()
        elif keycode == 52:
            if self.path is None:
                self.path = self.maze_manager.solve(self.start,
                                                    self.end)
            self.w.mlx_loop_exit(self.mlx_ptr)
