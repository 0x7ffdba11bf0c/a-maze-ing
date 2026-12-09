import random

class MatriceError():
    pass


class MazeGenerator():

    def print_maze(self, matrice: list[list[int]]):
        tileset: dict[str, str] = {
            "wall": "\x1b[0;39;49m██",
            "42": "\x1b[0;38;5;8;49m██",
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
                elif case == 42:
                    print(tileset["42"], end="")
                elif case == 2:
                    print(tileset["entry"], end="")
                elif case == 3:
                    print(tileset["exit"], end="")
                elif case == 4:
                    print(tileset["soluce"], end="")
                else: 
                    raise ValueError("\x1b[0;31;49m[ERROR] The matrice given as parameter is invalid")
            print()


class MatriceGenerator():

    def __init__(self, entry: tuple[int, int], exit: tuple[int, int], lenght: int, width: int, s: int, perfect: bool):
        self.width: int = width
        self.lenght: int = lenght
        self.w: int = 2 * width + 1
        self.h: int = 2 * lenght + 1
        self._entryx: int = 2 * entry[0] + 1
        self._entryy: int = 2 * entry[1] + 1
        self._exitx: int = 2 * exit[0] + 1
        self._exity: int = 2 * exit[1] + 1
        self.entry: tuple[int, int] = entry
        self.exit: tuple[int, int] = exit
        self.perfect: bool = perfect
        self.seed: int = s
        self.en: dict[str, list[int]] = {
            "entry": [self._entryx, self._entryy],
            "exit": [self._exitx, self._exity]
        }
        self.rng = random.Random(s)

    def coord_verif(self, x: int, y: int, matrice: list[list[int]]) -> dict[str, bool]:
        ok: dict[str, bool] = {
            "South": False,
            "North": False,
            "East": False,
            "West": False
        }
        w: int = len(matrice)
        l: int = len(matrice[0])

        if y - 2 > 0:
            if matrice[y - 1][x] == 1 and matrice[y - 2][x] == 1:
                ok["North"] = True
        if y + 2 < w - 1:
            if matrice[y + 1][x] == 1 and matrice[y + 2][x] == 1:
                ok["South"] = True
        if x + 2 < l - 1:
            if matrice[y][x + 1] == 1 and matrice[y][x + 2] == 1:
                ok["East"] = True
        if x - 2 > 0:
            if matrice[y][x - 1] == 1 and matrice[y][x - 2] == 1:
                ok["West"] = True

        return ok


    def deadend_verif(self, x: int, y: int, matrice: list[list[int]]) -> dict[str, bool]:
        ok: dict[str, bool] = {
            "South": False,
            "North": False,
            "East": False,
            "West": False
        }
        w: int = len(matrice)
        l: int = len(matrice[0])

        if y - 2 > 0:
            if matrice[y - 1][x] == 1 and not self.is_blocked(matrice[y - 2][x]):
                ok["North"] = True
        if y + 2 < w - 1:
            if matrice[y + 1][x] == 1 and not self.is_blocked(matrice[y + 2][x]):
                ok["South"] = True
        if x + 2 < l - 1:
            if matrice[y][x + 1] == 1 and not self.is_blocked(matrice[y][x + 2]):
                ok["East"] = True
        if x - 2 > 0:
            if matrice[y][x - 1] == 1 and not self.is_blocked(matrice[y][x - 2]):
                ok["West"] = True

        return ok


    def add_42(self, matrice: list[list[int]]) -> list[list[int]]:
        PATTERN_42 = [
            "#...###",
            "#.....#",
            "###.###",
            "..#.#..",
            "..#.###",
        ]
        pat_h: int = len(PATTERN_42)
        pat_w: int = len(PATTERN_42[0])

        if self.lenght < pat_h + 2 or self.width < pat_w + 2:
            raise ValueError("\x1b[0;31;49m[ERROR] maze too small to draw the '42' pattern")

        start_cx: int = self.width // 2 - pat_w // 2
        start_cy: int = self.lenght // 2 - pat_h // 2

        for dy, line in enumerate(PATTERN_42):
            for dx, char in enumerate(line):
                if char == "#":
                    mx: int = 2 * (start_cx + dx) + 1
                    my: int = 2 * (start_cy + dy) + 1
                    for yy in range(my - 1, my + 2):
                        for xx in range(mx - 1, mx + 2):
                            matrice[yy][xx] = 42
        return matrice

    def is_3by3(self, matrice: list[list[int]], x: int, y: int) -> bool:
        h: int = len(matrice)
        w: int = len(matrice[0])
        for y0 in range(y - 4, y + 1, 2):
            for x0 in range(x - 4, x + 1, 2):
                if x0 < 1 or y0 < 1 or x0 + 4 > w - 2 or y0 + 4 > h - 2:
                    continue
                if all(not self.is_blocked(matrice[yy][xx])
                       for yy in range(y0, y0 + 5)
                       for xx in range(x0, x0 + 5)
                       if xx % 2 == 1 or yy % 2 == 1):
                    return True
        return False

    def count_loops(self, matrice: list[list[int]]) -> int:
        cells: int = 0
        edges: int = 0
        for y in range(1, len(matrice) - 1, 2):
            for x in range(1, len(matrice[0]) - 1, 2):
                if self.is_blocked(matrice[y][x]):
                    continue
                cells += 1
                if not self.is_blocked(matrice[y][x + 1]):
                    edges += 1
                if not self.is_blocked(matrice[y + 1][x]):
                    edges += 1
        return edges - cells + 1

    def draw_path(self, matrice: list[list[int]], dir: str, cur: list[int]) -> tuple[list[list[int]], list[int]]:
        x: int = cur[0]
        y: int = cur[1]
        if dir == "South":
            matrice[y + 1][x] = 0
            matrice[y + 2][x] = 0
            cur[1] += 2
        elif dir == "North":
            matrice[y - 1][x] = 0
            matrice[y - 2][x] = 0
            cur[1] -= 2
        elif dir == "East":
            matrice[y][x + 1] = 0
            matrice[y][x + 2] = 0
            cur[0] += 2
        elif dir == "West":
            matrice[y][x - 1] = 0
            matrice[y][x - 2] = 0
            cur[0] -= 2

        return matrice, cur

    def is_blocked(self, value: int) -> bool:
        return value in (1, 42)

    def remove_deadends(self, matrice: list[list[int]]) -> list[list[int]]:
        changed: bool = True
        while changed:
            before: list[list[int]] = [row.copy() for row in matrice]
            for y in range(1, len(matrice) - 1, 2):
                for x in range(1, len(matrice[0]) - 1, 2):
                    if not self.is_blocked(matrice[y][x]):
                        matrice = self.link(matrice, [x, y])
            changed = matrice != before
        return matrice

    def link(self, matrice: list[list[int]], cur: list[int]) -> list[list[int]]:
        x: int = cur[0]
        y: int = cur[1]
        opposite: dict[str, str] = {
            "North": "South", "South": "North",
            "East": "West", "West": "East"
        }
        pos: dict[str, tuple[int, int]] = {
            "North": (x, y - 1), "South": (x, y + 1),
            "East": (x + 1, y), "West": (x - 1, y)
        }
        openings: list[str] = [d for d, (px, py) in pos.items()
                               if not self.is_blocked(matrice[py][px])]
        if len(openings) != 1:
            return matrice

        dirs: dict[str, bool] = self.deadend_verif(x, y, matrice)
        straight: str = opposite[openings[0]]
        others: list[str] = [d for d, v in dirs.items() if v and d != straight]
        self.rng.shuffle(others)

        for d in [straight] + others:
            if not dirs[d]:
                continue
            wx, wy = pos[d]
            matrice[wy][wx] = 0
            if not self.is_3by3(matrice, x, y):
                return matrice
            matrice[wy][wx] = 1

        return matrice

    def path_gen(self, matrice: list[list[int]]) -> list[list[int]]:
        cur: list[int] = self.en["entry"].copy()
        path: list[list[int]] = []
        blocked: bool = False
        x: int
        y: int
        dirs: dict[str, bool] = {}
        dir: str = ""
        while not blocked:
            x = cur[0]
            y = cur[1]
            dirs = self.coord_verif(x, y, matrice)
            dirs = {
                k: v
                for k, v in dirs.items()
                if v != False
            }
            if not dirs:
                if not path:
                    blocked = True
                    break
                cur = path.pop()
                continue
            dir = self.rng.choice(list(dirs.keys()))
            path.append(cur.copy())
            matrice, cur = self.draw_path(matrice, dir, cur)
            
        return matrice

    def new_matrice(self) -> list[list[int]]:
        matrice: list[list[int]] = []
        row: list[int] = []
        cells: dict[str, tuple[int, int]] = {
            "ENTRY": self.entry,
            "EXIT": self.exit
        }

        for _ in range(self.h):
            row = []
            for _ in range(self.w):
                row.append(1)
            matrice.append(row)
        matrice = self.add_42(matrice)

        for name, (cx, cy) in cells.items():
            if not (0 <= cx < self.width and 0 <= cy < self.lenght):
                raise ValueError(f"\x1b[0;31;49m{name} {cx},{cy} is outside the maze")
            if matrice[2 * cy + 1][2 * cx + 1] == 42:
                raise ValueError(f"\x1b[0;31;49m{name} {cx},{cy} is inside the '42' pattern")
        if self.entry == self.exit:
            raise ValueError("\x1b[0;31;49mENTRY and EXIT must be different")
        matrice[self._entryy][self._entryx] = 0
        matrice = self.path_gen(matrice)
        matrice[self._entryy][self._entryx] = 2
        matrice[self._exity][self._exitx] = 3
        if not self.perfect:
            matrice = self.remove_deadends(matrice)
        return matrice


def main() -> None:
    try:
        seed = int(input("Entrez votre seed: "))
    except ValueError as err:
        print(f"\x1b[0;31;49m{err}")
        seed = 42
        print("seed set by default to 42")
    perfect: bool = False
    width = 20 #x
    lenght = 15 #y
    entry = (0, 0) #(x, y)
    exit = (width - 1, lenght - 1) #(x, y)
    try:
        matrice = MatriceGenerator(entry, exit, lenght, width, seed, perfect).new_matrice()
        MazeGenerator().print_maze(matrice)
    except ValueError as err:
        print(err) 
    
    for row in matrice:
        for i in range(len(row)):
            if row[i] == 42:
                row[i] = 1
    for x in matrice:
        print(x)

if __name__ == "__main__":
    main()