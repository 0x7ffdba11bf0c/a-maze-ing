from typing import Any
from mlx import Mlx


class Window:
    w: Any
    mlx_ptr: Any
    win_ptr: Any
    width: int
    height: int

    class MazeInfo:
        def __init__(self, x: int, y: int, size: int, thickness: int) -> None:
            self.x = x
            self.y = y
            self.size = size
            self.thickness = thickness
    maze_info: MazeInfo

    def __init__(self, width: int, height: int, window_name: str) -> None:
        self.width = width
        self.height = height
        self.w = Mlx()
        self.mlx_ptr = self.w.mlx_init()
        self.win_ptr = self.w.mlx_new_window(self.mlx_ptr, width, height,
                                             window_name)
        self.w.mlx_hook(self.win_ptr, 33, 0, self.on_close, None)
        self.w.mlx_key_hook(self.win_ptr, self.on_key, None)

    def run(self) -> None:
        self.w.mlx_loop_hook(self.mlx_ptr, self.update, None)
        self.w.mlx_loop(self.mlx_ptr)

    def draw_text(self, x: int, y: int, color: int, text: str) -> None:
        self.w.mlx_string_put(self.mlx_ptr, self.win_ptr, x, y, color, text)

    def draw_rect(self, start_x: int, start_y: int, width: int, height: int,
                  color: int) -> None:
        for y in range(start_y, start_y + height):
            for x in range(start_x, start_x + width):
                self.w.mlx_pixel_put(self.mlx_ptr, self.win_ptr, x, y, color)

    def draw_outline(self, x: int, y: int, size: int, thickness: int,
                     color: int) -> None:
        far = x + size - thickness
        rects = [
            (x, y, size, thickness),                     # haut
            (x, y, thickness, size),                     # gauche
            (far, y, thickness, size),                   # droite
            (x, y + size - thickness, size, thickness),  # bas
        ]
        self.maze_info = self.MazeInfo(x, y, size, thickness)
        for rx, ry, rw, rh in rects:
            self.draw_rect(rx, ry, rw, rh, color)
        inputs: str = "1: regen      2: path      3: color      4: quit"
        self.draw_text(50, 600, color, inputs)

    def _get_border_width(self, start: int, thickness: int, size: int,
                          margin: int = 0) -> int:
        start = start + thickness + margin
        width = size + start
        width = width - 2 * (thickness + margin)
        return width

    def _get_cell_size(self, maze: list[list[int]], margin: int = 0) -> int:
        width_x = self._get_border_width(self.maze_info.x,
                                         self.maze_info.thickness,
                                         self.maze_info.size, margin)

        width_y = self._get_border_width(self.maze_info.y,
                                         self.maze_info.thickness,
                                         self.maze_info.size, margin)

        cell_size_x = width_x // len(maze)
        cell_size_y = width_y // len(maze[0])
        return cell_size_x if cell_size_x < cell_size_y else cell_size_y

    def draw_maze(self, maze: list[list[int]], color: int,
                  margin: int = 0) -> None:
        start_x = self.maze_info.x + self.maze_info.thickness + margin
        start_y = self.maze_info.y + self.maze_info.thickness + margin
        cell_size = self._get_cell_size(maze)
        for y in range(len(maze)):
            for x in range(len(maze[0])):
                if maze[y][x] == 1:
                    self.draw_rect(start_x + x * cell_size,
                                   start_y + y * cell_size,
                                   cell_size, cell_size, color)

    def refresh(self) -> None:
        pass

    def update(self, param: Any) -> None:
        self.refresh()

    def on_close(self, param: Any) -> None:
        self.w.mlx_loop_exit(self.mlx_ptr)

    def on_key(self, keycode: int, param: Any) -> None:
        if keycode == 49:
            print("1")
        if keycode == 50:
            print("2")
        if keycode == 51:
            print("3")
        if keycode == 52:
            self.w.mlx_loop_exit(self.mlx_ptr)
