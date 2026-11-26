class Hora:
    def __init__(self, horas=0, minutos=0, segundos=0):
        self.horas = horas
        self.minutos = minutos
        self.segundos = segundos
        
    def establecer_horas(self, horas):
        self.horas = horas % 24

    def establecer_minutos(self, minutos):
        self.minutos = minutos % 60

    def establecer_segundos(self, segundos):
        self.segundos = segundos % 60

    def obtener_horas(self):
        return self.horas

    def obtener_minutos(self):
        return self.minutos

    def obtener_segundos(self):
        return self.segundos

    def avanzar(self):
        self.segundos += 1

        if self.segundos == 60:
            self.segundos = 0
            self.minutos += 1

        if self.minutos == 60:
            self.minutos = 0
            self.horas += 1

        if self.horas == 24:
            self.horas = 0

    def poner_a_cero(self):
        self.horas = 0
        self.minutos = 0
        self.segundos = 0

    def visualizar(self):
        print(f"Hora: {self.horas:02d}:{self.minutos:02d}:{self.segundos:02d}")

hora = Hora(10, 30, 59)

print("Hora inicial:")
hora.visualizar()

hora.avanzar()
print("Despues de avanzar:")
hora.visualizar()

hora.poner_a_cero()
print("Despues de poner a cero:")
hora.visualizar()
