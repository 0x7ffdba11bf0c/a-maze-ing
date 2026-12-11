from window import Window
from maze import MazeManager
from maze_generator import MazeGenerator, MatriceGenerator
import parsing


def init_window(maze: list[list[int]], start: tuple[int, int],
                end: tuple[int, int]):
    maze_manager: MazeManager = MazeManager()
    maze_manager.current_maze = maze

    window: Window = Window(600, 650, "A-Maze-ing", start, end, 10, 10, 580, 5)
    window.maze_manager = maze_manager
    window.draw_all()
    window.run()


def tui() -> None:
    try:
        seed = int(input("Entrez votre seed: "))
    except ValueError as err:
        print(f"\x1b[0;31;49m{err}\x1b[0;39;49m")
        seed = 42
        print("seed set by default to 42")
    perfect: bool = False
    width = 20  # x
    lenght = 20  # y
    entry = (0, 0)  # (x, y)
    exit = (width - 1, lenght - 1)  # (x, y)
    print_path: bool = False
    ci = 0
    try:
        while True:
            mat_gen = MatriceGenerator(entry, exit, lenght, width, seed,
                                       perfect)
            matrice = mat_gen.new_matrice()
            MazeGenerator().print_maze(matrice, print_path, ci, entry, exit, )
            print("=== A-Maze-Ing ===")
            print("1. Re-generate a new maze")
            print("2. Show / Hide the shortest path")
            print("3. Rotate the wall colours")
            print("4. Quit")
            choice: str = input("Choice? (1-4): ")
            if choice == "1":
                seed += 1
            elif choice == "2":
                print_path = not print_path
            elif choice == "3":
                ci += 1
                if ci > 5:
                    ci = 0
            elif choice == "4":
                return
            else:
                print_error("please choose between 1 and 4")
    except ValueError as err:
        print_error(err)


def print_error(msg: str):
    red: str = '\x1b[0;31;49m'
    print(f"{red}[ERROR]: {msg}{red}")


def gui() -> None:
    pass
    #  init_window(matrice, (1, 1), (w * 2 - 1, l * 2 - 1))
        print(err)


def gui():
    try:
        seed = int(input("Entrez votre seed: "))
    except ValueError as err:
        print(f"\x1b[0;31;49m{err}\x1b[0;39;49m")
        seed = 42
        print("seed set by default to 42")
    perfect: bool = False
    width = 20  # x
    lenght = 20  # y
    entry = (0, 0)  # (x, y)
    exit = (width - 1, lenght - 1)  # (x, y)
    mat_gen = MatriceGenerator(entry, exit, lenght, width, seed,
                               perfect)
    matrice = mat_gen.new_matrice()
    init_window(matrice, (1, 1), (width * 2 - 1, lenght * 2 - 1))


def main() -> None:
    infos: dict[str, str] = {}
    try:
        infos = parsing.read_config("config.txt")
    except ValueError as err:
        print_error(err)
        infos = {"WIDTH": "20", "HEIGHT": "15", "PERFECT": "False",
                 "ENTRY": "0, 0", "EXIT": "19, 14"}
        print("setting default values")
        return
    try:
        seed = int(input("Entrez votre seed: "))
    except ValueError as err:
        print_error(err)
        seed = 42
        print("seed set by default to 42")
    try:
        perf: bool = parsing.parse_bool(infos["PERFECT"])
        w: int = int(infos["WIDTH"])
        l: int = int(infos["HEIGHT"])
        ent: tuple[int, int] = parsing.parse_coords(infos["ENTRY"])
        ex: tuple[int, int] = parsing.parse_coords(infos["EXIT"])
    except ValueError as err:
        print_error(err)
    try:
        matrice = MatriceGenerator(ent, ex, l, w, seed, perf).new_matrice()
        MazeGenerator().print_maze(matrice)
    except ValueError as err:
        print_error(err)
    print("1. TUI")
    print("2. GUI (using mlx)")
    choice: str = input("Choice: ")
    if choice == "1":
        tui()
    elif choice == "2":
        gui()
    else:
        print("\x1b[0;31;49m[ERROR] please choose between 1 and 2\x1b[0;39;49m")
        main()


if __name__ == '__main__':
    main()
