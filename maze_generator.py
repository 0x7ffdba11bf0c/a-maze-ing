import random

class MatriceError():
    pass


class MazeGenerator():

    def print_maze(self, matrice: list[list[int]]):
        tileset: dict[str, str] = {
            "wall": "\x1b[0;39;49m██",
            "path": "\x1b[0;39;49m  ",
            "entry": "\x1b[0;32;49m██",
            "exit": "\x1b[0;31;49m██",
            "soluce": "\x1b[0;33;49m██"
        }

        for row in matrice:
            for case in row:
                if case == 0:
                    print(tileset["path"], end="")
                elif case == 1:
                    print(tileset["wall"], end="")
                elif case == 2:
                    print(tileset["entry"], end="")
                elif case == 3:
                    print(tileset["exit"], end="")
                elif case == 4:
                    print(tileset["soluce"], end="")
                else: 
                    print(f"[ERROR] The matrice given as parameter is invalid")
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