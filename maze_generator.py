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
                if x == 0 or y == 0 or x == width - 1 or y == lenght - 1:
                    row.append(1)
                elif x == 1 or y == 1 or x == width - 2 or y == lenght - 2:
                    value = random.randint(0, 100)
                    if value % 10 == 0:
                        row.append(1)
                    else:
                        row.append(0)
                else:
#                   algo de backtracking pour les murs et choix en fonction de 
#                   config.txt (deadend active ou non, maze parfait ou non)
#                   a faire. Pour l'instant c du random 100%
                    value = random.randint(0, 100)
                    if value % 3 == 0:
                        row.append(1)
                    else:
                        row.append(0)
            matrice.append(row)
        matrice[self._entryy][self._entryx] = 2
        matrice[self._exity][self._exitx] = 3
        return matrice


def main() -> None:
    seed: int = int(input("veuillez entrer la seed de votre maze: "))
    width: int = 20
    lenght: int = 15
    entry: tuple[int, int] = (0,0)
    exit: tuple[int, int] = (19, 14)
    matrice = MatriceGenerator(entry, exit).new_matrice(lenght, width, seed)
    MazeGenerator().print_maze(matrice)

if __name__ == "__main__":
    main()