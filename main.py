from window import Window
from color import Color
from maze import MazeManager
from test import MazeGenerator, MatriceGenerator


def init_window(maze: list[list[int]], start: tuple[int, int], end: tuple[int, int]):
    maze_manager: MazeManager = MazeManager()
    maze_manager.current_maze = maze

    window: Window = Window(600, 650, "A-Maze-ing", start, end, 10, 10, 580, 5)
    window.maze_manager = maze_manager
    window.draw_all()
    window.run()


def main() -> None:
    try:
        seed = int(input("Entrez votre seed: "))
    except ValueError as err:
        print(f"\x1b[0;31;49m{err}")
        seed = 42
        print("seed set by default to 42")
    perfect: bool = False
    width = 20  # x
    lenght = 20  # y
    entry = (0, 0)  # (x, y)
    exit = (width - 1, lenght - 1)  # (x, y)
    try:
        matrice = MatriceGenerator(entry, exit, lenght, width, seed, perfect).new_matrice()
        MazeGenerator().print_maze(matrice)
    except ValueError as err:
        print(err)

    #for row in matrice:
    #    for i in range(len(row)):
    #        if row[i] == 42:
    #            row[i] = 1
    for x in matrice:
        print(x)

    init_window(matrice, (1, 1), (width * 2 - 1, lenght * 2 - 1))


if __name__ == '__main__':
    main()
