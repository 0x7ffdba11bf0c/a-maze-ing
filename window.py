from typing import Any
from color import Color
from mlx import Mlx
from maze import MazeManager
from output import process_output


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
                 x: int, y: int, size: int, thickness: int) -> None:
        self.width = width
        self.height = height
        self.w = Mlx()
        self.mlx_ptr = self.w.mlx_init()
        self.win_ptr = self.w.mlx_new_window(self.mlx_ptr, width, height,
                                             window_name)
        self.w.mlx_hook(self.win_ptr, 33, 0, self.on_close, None)
        self.w.mlx_key_hook(self.win_ptr, self.on_key, None)
        self.colors = [Color.WHITE, Color.RED, Color.BLUE, Color.GREEN]
        self.path_colors = [Color.rgb(200, 200, 200), Color.rgb(200, 0, 0),
                            Color.rgb(0, 0, 200), Color.rgb(0, 200, 0)]
        self.color_index = 0
        self.maze_manager = MazeManager()
        self.maze_info = self.MazeInfo(x, y, size, thickness)
        self.path_showed = False
        self.path = None
        self.start = start
        self.start_color = Color.rgb(200, 100, 0)
        self.end = end
        self.end_color = Color.rgb(150, 200, 0)
        self.ft_colors = [Color.rgb(100, 100, 100), Color.rgb(100, 0, 0),
                          Color.rgb(0, 0, 100), Color.rgb(0, 100, 0)]

    def run(self) -> None:
        self.w.mlx_loop(self.mlx_ptr)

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
        far = x + size - thickness
        rects = [
            (x, y, size, thickness),
            (x, y, thickness, size),
            (far, y, thickness, size),
            (x, y + size - thickness, size, thickness),
        ]
        self.maze_info = self.MazeInfo(x, y, size, thickness)
        for rx, ry, rw, rh in rects:
            self.draw_rect(rx, ry, rw, rh, color)
        inputs: str = "1: regen      2: path      3: color      4: quit"
        self.draw_text(50, 600, color, inputs)

    def _get_border_width(self, thickness: int, size: int) -> int:
        return size - 2 * thickness

    def _cell_rect(self, x: int, y: int, rows: int,
                   cols: int) -> tuple[int, int, int, int]:
        info = self.maze_info
        inner = self._get_border_width(info.thickness, info.size)
        origin_x = info.x + info.thickness
        origin_y = info.y + info.thickness
        left = origin_x + x * inner // cols
        right = origin_x + (x + 1) * inner // cols
        top = origin_y + y * inner // rows
        bottom = origin_y + (y + 1) * inner // rows
        return left, top, right - left, bottom - top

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
                    self.draw_rect(*self._cell_rect(x, y, rows, cols),
                                   self.ft_colors[self.color_index])

    def on_close(self, param: Any) -> None:
        self.w.mlx_loop_exit(self.mlx_ptr)

    def get_color(self) -> int:
        return self.colors[self.color_index]

    def get_path_color(self) -> int:
        return self.path_colors[self.color_index]

    def next_color(self) -> None:
        self.color_index = (self.color_index + 1) % len(self.colors)

    def _draw_marker(self, x: int, y: int, color: int) -> None:
        maze = self.maze_manager.current_maze
        left, top, w, h = self._cell_rect(x, y, len(maze), len(maze[0]))
        inset = max(1, min(w, h) // 4)
        self.draw_rect(left + inset, top + inset,
                       w - 2 * inset, h - 2 * inset, color)

    def draw_path(self, path: list[tuple[int, int]]) -> None:
        color = self.get_path_color() if self.path_showed else Color.BLACK
        for x, y in path:
            self._draw_marker(x, y, color)

    def draw_start_and_end(self) -> None:
        cells: list[tuple[int, int, int]] = [(*self.start, self.start_color),
                                             (*self.end, self.end_color)]
        for x, y, color in cells:
            print(x, y)
            self._draw_marker(x, y, color)

    def draw_all(self) -> None:
        self.draw_outline(self.maze_info.x, self.maze_info.y,
                          self.maze_info.size, self.maze_info.thickness,
                          self.get_color())
        self.draw_maze(self.maze_manager.current_maze,
                       self.get_color())
        #  self.draw_start_and_end()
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
                print(self.start, self.end)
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
                print(self.start, self.end)
                self.path = self.maze_manager.solve(self.start,
                                                    self.end)
            process_output(self.maze_manager.current_maze, self.path,
                           self.start, self.end)
            self.w.mlx_loop_exit(self.mlx_ptr)
