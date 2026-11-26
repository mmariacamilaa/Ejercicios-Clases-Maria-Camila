class Calculadora:
    def __init__(self):
        self.numero1 = 0
        self.numero2 = 0

    def leer_numeros(self):
        self.numero1 = float(input("Ingrese el primer numero: "))
        self.numero2 = float(input("Ingrese el segundo numero: "))

    def sumar(self):
        return self.numero1 + self.numero2

    def restar(self):
        return self.numero1 - self.numero2

    def multiplicar(self):
        return self.numero1 * self.numero2

    def dividir(self):
        if self.numero2 != 0:
            return self.numero1 / self.numero2
        else:
            return "No se puede dividir entre cero"

    def imprimir_resultados(self):
        print("Suma:", self.sumar())
        print("Resta:", self.restar())
        print("Multiplicacion:", self.multiplicar())
        print("Division:", self.dividir())

calculadora = Calculadora()
calculadora.leer_numeros()
calculadora.imprimir_resultados()
