import math


class Figure:
    def dimention(self):
        return None

    def perimetr(self):
        return None

    def square(self):
        return None

    def squareSurface(self):
        return None

    def squareBase(self):
        return None

    def height(self):
        return None

    def volume(self):
        return None


class Triangle(Figure):
    def __init__(self, a, b, c):
        self.a = float(a)
        self.b = float(b)
        self.c = float(c)

    def dimention(self):
        return 2

    def perimetr(self):
        return self.a + self.b + self.c

    def square(self):
        p = (self.a + self.b + self.c) / 2
        return math.sqrt(abs(p * (p - self.a) * (p - self.b) * (p - self.c)))

    def volume(self):
        return self.square()

class Rectangle(Figure):
    def __init__(self, a, b):
        self.a = float(a)
        self.b = float(b)

    def dimention(self):
        return 2

    def perimetr(self):
        return 2 * (self.a + self.b)

    def square(self):
        return self.a * self.b

    def volume(self):
        return self.square()


class Trapeze(Figure):
    def __init__(self, a, b, c, d):
        self.a = float(a)
        self.b = float(b)
        self.c = float(c)
        self.d = float(d)

    def dimention(self):
        return 2

    def perimetr(self):
        return self.a + self.b + self.c + self.d

    def square(self):
        p = self.perimetr() / 2
        diff = abs(self.a - self.b)
        if diff == 0:
            return self.a * self.c
        x = (diff ** 2 + self.c ** 2 - self.d ** 2) / (2 * diff)
        h = math.sqrt(abs(self.c ** 2 - x ** 2))
        return (self.a + self.b) / 2 * h

    def volume(self):
        return self.square()


class Parallelogram(Figure):
    def __init__(self, a, b, h):
        self.a = float(a)
        self.b = float(b)
        self.h_val = float(h)

    def dimention(self):
        return 2

    def perimetr(self):
        return 2 * (self.a + self.b)

    def square(self):
        return self.a * self.h_val

    def volume(self):
        return self.square()


class Circle(Figure):
    def __init__(self, r):
        self.r = float(r)

    def dimention(self):
        return 2

    def perimetr(self):
        return 2 * math.pi * self.r

    def square(self):
        return math.pi * (self.r ** 2)

    def volume(self):
        return self.square()


class Ball(Circle):
    def dimention(self):
        return 3

    def squareSurface(self):
        return 4 * math.pi * (self.r ** 2)

    def volume(self):
        return (4 / 3) * math.pi * (self.r ** 3)


class TriangularPyramid(Triangle):
    def __init__(self, a, h):
        super().__init__(a, a, a)
        self.h_val = float(h)

    def dimention(self):
        return 3

    def perimetr(self):
        return None

    def square(self):
        return None

    def squareBase(self):
        return super().square()

    def height(self):
        return self.h_val

    def volume(self):
        return (1 / 3) * self.squareBase() * self.h_val


class QuadrangularPyramid(Rectangle):
    def __init__(self, a, b, h):
        super().__init__(a, b)
        self.h_val = float(h)

    def dimention(self):
        return 3

    def perimetr(self):
        return None

    def square(self):
        return None

    def squareBase(self):
        return super().square()

    def height(self):
        return self.h_val

    def volume(self):
        return (1 / 3) * self.squareBase() * self.h_val


class RectangularParallelepiped(Rectangle):
    def __init__(self, a, b, c):
        super().__init__(a, b)
        self.c_val = float(c)

    def dimention(self):
        return 3

    def perimetr(self):
        return None

    def square(self):
        return None

    def squareBase(self):
        return super().square()

    def height(self):
        return self.c_val

    def volume(self):
        return self.squareBase() * self.c_val


class Cone(Circle):
    def __init__(self, r, h):
        super().__init__(r)
        self.h_val = float(h)

    def dimention(self):
        return 3

    def perimetr(self):
        return None

    def square(self):
        return None

    def squareBase(self):
        return super().square()

    def height(self):
        return self.h_val

    def volume(self):
        return (1 / 3) * self.squareBase() * self.h_val


class TriangularPrism(Triangle):
    def __init__(self, a, b, c, h):
        super().__init__(a, b, c)
        self.h_val = float(h)

    def dimention(self):
        return 3

    def perimetr(self):
        return None

    def square(self):
        return None

    def squareBase(self):
        return super().square()

    def height(self):
        return self.h_val

    def volume(self):
        return self.squareBase() * self.h_val


def main():
    classes_map = {
        "Triangle": Triangle,
        "Rectangle": Rectangle,
        "Trapeze": Trapeze,
        "Parallelogram": Parallelogram,
        "Circle": Circle,
        "Ball": Ball,
        "TriangularPyramid": TriangularPyramid,
        "QuadrangularPyramid": QuadrangularPyramid,
        "RectangularParallelepiped": RectangularParallelepiped,
        "Cone": Cone,
        "TriangularPrism": TriangularPrism
    }

    filenames = ["input01.txt", "input02.txt", "input03.txt"]

    with open("output.txt", "w", encoding="utf-8") as out_file:
        for filename in filenames:
            figures = []
            try:
                with open(filename, "r") as file:
                    for line in file:
                        parts = line.strip().split()
                        if not parts:
                            continue
                        name = parts[0]
                        args = parts[1:]
                        if name in classes_map:
                            try:
                                obj = classes_map[name](*args)
                                figures.append(obj)
                            except:
                                continue
            except FileNotFoundError:
                continue

            if not figures:
                continue

            max_figure = figures[0]
            max_vol = figures[0].volume()

            for fig in figures:
                vol = fig.volume()
                if vol > max_vol:
                    max_vol = vol
                    max_figure = fig

            out_file.write(f"--- {filename} ---\n")
            out_file.write(f"Найбiльша фiгура: {max_figure.__class__.__name__}\n")
            out_file.write(f"Мiра: {max_vol}\n\n")

if __name__ == "__main__":
    main()