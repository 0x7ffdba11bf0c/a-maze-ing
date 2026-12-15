from window import Window
from mazeManager import MazeManager
import parsing
from output import process_output


def init_window(maze: list[list[int]], start: tuple[int, int],
                end: tuple[int, int], manager: MazeManager
                ) -> tuple[list[list[int]], list[tuple[int, int]]]:
    window: Window = Window(600, 500, "A-Maze-ing", start, end,
                            10, -50, 580, 5, maze, manager)
    window.draw_all()
    return window.run()


def tui(seed: int, entry: tuple[int, int], exit: tuple[int, int],
        width: int, lenght: int, perfect: bool, manager: MazeManager
        ) -> tuple[list[list[int]], list[tuple[int, int]]]:
    print_path: bool = False
    ci = 0
    matrice = manager.generate()
    while True:
        manager.print_maze(matrice, print_path, ci, entry, exit)
        print("=== A-Maze-Ing ===")
        print("1. Re-generate a new maze")
        print("2. Show / Hide the shortest path")
        print("3. Rotate the wall colours")
        print("4. Quit")
        choice: str = input("Choice? (1-4): ")
        if choice == "1":
            matrice = manager.generate()
        elif choice == "2":
            print_path = not print_path
        elif choice == "3":
            ci = (ci + 1) % 6
        elif choice == "4":
            return matrice, manager.solve()
        else:
            print_error("please choose between 1 and 4")


def print_error(msg: str):
    red: str = '\x1b[0;31;49m'
    print(f"{red}[ERROR]: {msg}{red}")


def gui(matrice: list[list[int]], start: tuple[int, int],
        end: tuple[int, int], manager: MazeManager
        ) -> tuple[list[list[int]], list[tuple[int, int]]]:
    return init_window(matrice, (2 * start[0] + 1, 2 * start[1] + 1),
                       (2 * end[0] + 1, 2 * end[1] + 1), manager)


def main() -> None:
    infos: dict[str, str] = {}
    res: tuple[list[list[int]], list[tuple[int, int]]]
    manager: MazeManager
    try:
        infos = parsing.read_config("config.txt")
    except ValueError as err:
        print_error(str(err))
        infos = {"WIDTH": "20", "HEIGHT": "15", "PERFECT": "False",
                 "ENTRY": "0, 0", "EXIT": "19, 14"}
        print("setting default values")
        return
    try:
        seed = int(input("Entrez votre seed: "))
    except ValueError as err:
        print_error(str(err))
        seed = 42
        print("seed set by default to 42")
    try:
        perf: bool = parsing.parse_bool(infos["PERFECT"])
        w: int = int(infos["WIDTH"])
        l: int = int(infos["HEIGHT"])
        ent: tuple[int, int] = parsing.parse_coords(infos["ENTRY"])
        ex: tuple[int, int] = parsing.parse_coords(infos["EXIT"])
        manager = MazeManager(w, l, ent, ex, seed, perf)
    except ValueError as err:
        print_error(str(err))
        return
    try:
        matrice = manager.generate()
    except ValueError as err:
        print_error(str(err))
        return
    print("1. TUI")
    print("2. GUI (using mlx)")
    choice: str = input("Choice: ")
    if choice == "1":
        res = tui(seed, ent, ex, w, l, perf, manager)
    elif choice == "2":
        res = gui(matrice, ent, ex, manager)
    else:
        print_error("please choose between 1 and 2")
        main()
    process_output(res[0], res[1],
                   (2 * ent[0] + 1, 2 * ent[1] + 1),
                   (2 * ex[0] + 1, 2 * ex[1] + 1))


if __name__ == '__main__':
    main()
