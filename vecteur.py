class Vecteur2D:
    def __init__(self, x: float, y: float):
        self._x = x
        self._y = y

    # Lecture seule : un objet hachable ne doit pas changer
    @property
    def x(self):
        return self._x

    @property
    def y(self):
        return self._y

    def __add__(self, autre):
        if not isinstance(autre, Vecteur2D):
            return NotImplemented
        return Vecteur2D(self.x + autre.x, self.y + autre.y)

    def __sub__(self, autre):
        if not isinstance(autre, Vecteur2D):
            return NotImplemented
        return Vecteur2D(self.x - autre.x, self.y - autre.y)

    def __mul__(self, scalaire):
        if not isinstance(scalaire, (int, float)):
            return NotImplemented
        return Vecteur2D(self.x * scalaire, self.y * scalaire)

    __rmul__ = __mul__  # permet 2 * v

    def __eq__(self, autre):
        if not isinstance(autre, Vecteur2D):
            return NotImplemented
        return (self.x, self.y) == (autre.x, autre.y)

    def __hash__(self):
        return hash((self.x, self.y))

    def __repr__(self):
        return f"Vecteur2D({self.x}, {self.y})"


if __name__ == "__main__":
    v1 = Vecteur2D(1, 2)
    v2 = Vecteur2D(3, 4)

    print(v1 + v2)
    print(v2 - v1)
    print(2 * v1)
    print(v1 == Vecteur2D(1, 2))
    print(len({v1, Vecteur2D(1, 2)}))