from window import Window
from color import Color
from maze import MazeManager
from maze_generator import MazeGenerator, MatriceGenerator


def init_window():
    seed: int = int(input("veuillez entrer la seed de votre maze: "))
    width: int = 20
    lenght: int = 15
    entry: tuple[int, int] = (0,0)
    exit: tuple[int, int] = (19, 14)
    maze_manager: MazeManager = MazeManager()
    maze_manager.current_maze = MatriceGenerator(entry, exit).new_matrice(lenght, width, seed)
    MazeGenerator().print_maze(maze_manager.current_maze)

    window: Window = Window(600, 650, "A-Maze-ing")
    window.draw_outline(10, 10, 580, 5, Color.WHITE)
    window.draw_maze(maze_manager.current_maze, Color.WHITE)
    window.maze_manager = maze_manager
    window.run()


if __name__ == '__main__':
    init_window()
