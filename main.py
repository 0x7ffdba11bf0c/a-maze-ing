from window import Window
from maze import MazeManager
from maze_generator import MazeGenerator, MatriceGenerator
import parsing
from output import process_output


def init_window(maze: list[list[int]], start: tuple[int, int],
                end: tuple[int, int]) -> tuple[list[list[int]],
                                               list[tuple[int, int]]]:
    window: Window = Window(600, 500, "A-Maze-ing", start, end,
                            10, -50, 580, 5, maze)
    window.draw_all()
    return window.run()


def tui(seed: int, entry: tuple[int, int], exit: tuple[int, int],
        width: int, lenght: int, perfect: bool
        ) -> tuple[list[list[int]], list[tuple[int, int]]]:
    print_path: bool = False
    ci = 0
    while True:
        matrice = MatriceGenerator(entry, exit, lenght, width, seed,
                                   perfect).new_matrice()
        MazeGenerator().print_maze(matrice, print_path, ci, entry, exit)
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
            ci = (ci + 1) % 6
        elif choice == "4":
            m_entry = (2 * entry[0] + 1, 2 * entry[1] + 1)
            m_exit = (2 * exit[0] + 1, 2 * exit[1] + 1)
            return matrice, MazeManager(matrice).solve(m_entry, m_exit)
        else:
            print_error("please choose between 1 and 4")


def print_error(msg: str):
    red: str = '\x1b[0;31;49m'
    print(f"{red}[ERROR]: {msg}{red}")


def gui(matrice: list[list[int]], start: tuple[int, int],
        end: tuple[int, int]) -> tuple[list[list[int]], list[tuple[int, int]]]:
    return init_window(matrice, (2 * start[0] + 1, 2 * start[1] + 1),
                       (2 * end[0] + 1, 2 * end[1] + 1))


def main() -> None:
    infos: dict[str, str] = {}
    res: tuple[list[list[int]], list[tuple[int, int]]]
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
        return
    try:
        matrice = MatriceGenerator(ent, ex, l, w, seed, perf).new_matrice()
    except ValueError as err:
        print_error(err)
        return
    print("1. TUI")
    print("2. GUI (using mlx)")
    choice: str = input("Choice: ")
    if choice == "1":
        res = tui(seed, ent, ex, w, l, perf)
    elif choice == "2":
        res = gui(matrice, ent, ex)
    else:
        print_error("please choose between 1 and 2")
        main()
    process_output(res[0], res[1],
                   (2 * ent[0] + 1, 2 * ent[1] + 1),
                   (2 * ex[0] + 1, 2 * ex[1] + 1))


if __name__ == '__main__':
    main()
