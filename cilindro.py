from circulo import Circulo

class Cilindro(Circulo):
    def __init__(self, x, y , radio, altura):
        super().__init__(x, y, radio)
        self._altura = altura

    @property
    def altura(self):
        return self._altura
    @altura.setter
    def altura(self, altura):
        self._altura = altura

    def calcular_volumen(self):
        return super().calcular_area() * self._altura

    def calcular_area(self):
        return super().calcular_area() * 2 * super().calcular_perimetro() * self._altura

    def __str__(self):
        return (f"Cilindro:\n"
                f"X = {self._x}\n"
                f"Y = {self._y}\n"
                f"Radio = {self._radio}\n"
                f"Volumen = {self.calcular_volumen()}\n"
                f"Area = {self.calcular_area()}")

cilindro = Cilindro(2,5,5,5)
cilindro.calcular_volumen()
cilindro.calcular_area()
print(cilindro)
