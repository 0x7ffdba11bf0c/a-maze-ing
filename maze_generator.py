import random
from maze import MazeManager


class MazeGenerator():

    def print_maze(self, matrice: list[list[int]], path: bool, ci: int,
                   entry: tuple[int, int], exit: tuple[int, int]):
        tileset: dict[str, str] = {
            "wall": "██",
            "path": "  ",
            "entry": "██",
            "exit": "██",
            "soluce": "██"
        }

        color: list[str] = [
            "Default",
            "Black",
            "Yellow",
            "Blue",
            "Magenta",
            "Cyan",
            "White"
        ]

        colors: dict[str, str] = {
            "Default": "\x1b[0;39;49m",
            "Black": "\x1b[0;30;49m",
            "Yellow": "\x1b[0;33;49m",
            "Blue": "\x1b[0;34;49m",
            "Magenta": "\x1b[0;35;49m",
            "Cyan": "\x1b[0;36;49m",
            "White": "\x1b[0;37;49m"
        }
        manager = MazeManager()
        manager.current_maze = matrice
        path: list[tuple[int, int]] = manager.solve(entry, exit)

        for y in len(matrice):
            for x in len(matrice[0]):
                pass
        for row in matrice:
            for case in row:
                if case == 0:
                    print(tileset["path"], end="")
                elif case == 1:
                    print(colors[color[ci]] + tileset["wall"], end="")
                elif case == 2:
                    print(tileset["entry"], end="")
                elif case == 3:
                    print(tileset["exit"], end="")
                elif case == 4:
                    print(tileset["soluce"], end="")
                else:
                    print("[ERROR] The matrice given as parameter is invalid")
            print()


class MatriceGenerator():

    def __init__(self, entry: tuple[int, int], exit: tuple[int, int]):
        self._entryx: int = entry[0] + 1
        self._entryy: int = entry[1] + 1
        self._exitx: int = exit[0] - 1
        self._exity: int = exit[1] - 1

    def new_matrice(self, lenght: int, width: int, s: int) -> list[list[int]]:
        random.seed(s)
        matrice: list[list[int]] = []
        row: list[int] = []

        for y in range(lenght):
            row = []
            for x in range(width):
                row.append(1)
            matrice.append(row)
        matrice[self._entryy][self._entryx] = 2
        matrice[self._exity][self._exitx] = 3
        return matrice
