from punto import Punto
from abc import ABC
import math

class Circulo(Punto, ABC):
    def __init__(self, x, y, radio):
        super().__init__(x, y)
        self._radio = radio

    @property
    def radio(self):
        return self._radio
    @radio.setter
    def radio(self, radio):
        self._radio = radio

    def calcular_area(self):
        return math.pi * self._radio ** 2

    def calcular_perimetro(self):
        return 2 * math.pi * self.radio

    def __str__(self):
        return (f"Circulo:\n"
                f"x = {self._x}\n"
                f"y = {self._y}\n"
                f"radio = {self._radio}\n"
                f"Area = {self.calcular_area()}\n"
                f"Perimetro = {self.calcular_perimetro()}")

# c1 = Circulo(5,6,10)
# c1.calcular_area()
# print(c1)