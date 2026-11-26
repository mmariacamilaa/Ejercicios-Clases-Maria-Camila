import math

class Circulo:
    def __init__(self):
        self.radio = 0

    def leer_radio(self):
        self.radio = float(input("Ingrese el radio del circulo: "))

    def calcular_area(self):
        area = math.pi * (self.radio ** 2)
        return area

    def imprimir_area(self):
        print("El area del circulo es:", round(self.calcular_area(), 2))

circulo = Circulo()
circulo.leer_radio()
circulo.imprimir_area()
