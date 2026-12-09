class Color:
    BLACK: int = 0xFF000000
    WHITE: int = 0xFFFFFFFF
    RED: int = 0xFFFF0000
    GREEN: int = 0xFF00FF00
    BLUE: int = 0xFF0000FF

    @staticmethod
    def rgb(r: int, g: int, b: int, a: int = 255) -> int:
        return (a << 24) | (r << 16) | (g << 8) | b
