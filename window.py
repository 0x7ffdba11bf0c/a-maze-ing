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
    color_index: int
    maze_manager: MazeManager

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
        self.colors = [Color.WHITE, Color.RED, Color.BLUE, Color.GREEN]
        self.color_index = 0
        self.maze_manager = MazeManager()

    def run(self) -> None:
        #  self.w.mlx_loop_hook(self.mlx_ptr, self.update, None)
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

    def get_cell_size(self, maze: list[list[int]], margin: int = 0) -> int:
        width_x = self._get_border_width(self.maze_info.x,
                                         self.maze_info.thickness,
                                         self.maze_info.size, margin)

        width_y = self._get_border_width(self.maze_info.y,
                                         self.maze_info.thickness,
                                         self.maze_info.size, margin)

        return min(width_x // len(maze[0]), width_y // len(maze))

    def _get_border_width(self, thickness: int, size: int) -> int:
        return size - 2 * thickness

    def _get_margin(self, inner: int, maze_w: int, maze_h: int) -> int:
        reste_x = inner - maze_w
        reste_y = inner - maze_h
        margin_x = reste_x // 2
        margin_y = reste_y // 2
        return min(margin_x, margin_y)

    def draw_maze(self, maze: list[list[int]], color: int) -> None:
        info = self.maze_info
        rows, cols = len(maze), len(maze[0])
        inner = self._get_border_width(info.thickness, info.size)
        origin_x = info.x + info.thickness
        origin_y = info.y + info.thickness
        for y in range(rows):
            top = origin_y + y * inner // rows
            bottom = origin_y + (y + 1) * inner // rows
            for x in range(cols):
                if maze[y][x] == 1:
                    left = origin_x + x * inner // cols
                    right = origin_x + (x + 1) * inner // cols
                    self.draw_rect(left, top, right - left,
                                   bottom - top, color)

    #  def refresh(self) -> None:
    #      pass

    #  def update(self, param: Any) -> None:
    #      self.refresh()

    def on_close(self, param: Any) -> None:
        self.w.mlx_loop_exit(self.mlx_ptr)

    def get_current_color(self) -> int:
        return self.colors[self.color_index]

    def next_color(self) -> None:
        self.color_index = (self.color_index + 1) % len(self.colors)

    def on_key(self, keycode: int, param: Any) -> None:
        if keycode == 49:
            print("1")
            #  maze_manager.generate_maze()
        elif keycode == 50:
            print("2")
        elif keycode == 51:
            self.w.mlx_clear_window(self.mlx_ptr, self.win_ptr)
            self.next_color()
            self.draw_outline(self.maze_info.x, self.maze_info.y,
                              self.maze_info.size, self.maze_info.thickness,
                              self.get_current_color())
            self.draw_maze(self.maze_manager.current_maze,
                           self.get_current_color())
        elif keycode == 52:
            self.w.mlx_loop_exit(self.mlx_ptr)
