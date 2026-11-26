class Numero:
    def __init__(self):
        self.numero = 0

    def leer_numero(self):
        self.numero = float(input("Ingrese un numero: "))

    def calcular_cuadrado(self):
        return self.numero ** 2

    def calcular_cubo(self):
        return self.numero ** 3

    def imprimir_resultados(self):
        print("Numero:", self.numero)
        print("Cuadrado:", self.calcular_cuadrado())
        print("Cubo:", self.calcular_cubo())

objeto = Numero()
objeto.leer_numero()
objeto.imprimir_resultados()
