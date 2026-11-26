class Persona:
    def __init__(self):
        self.nombre = ""
        self.fecha_nacimiento = ""
        self.anio_graduacion = 0

    def establecer_nombre(self, nombre):
        self.nombre = nombre

    def establecer_fecha(self, fecha):
        self.fecha_nacimiento = fecha

    def establecer_graduacion(self, anio):
        self.anio_graduacion = anio

    def obtener_nombre(self):
        return self.nombre

    def obtener_fecha(self):
        return self.fecha_nacimiento

    def obtener_graduacion(self):
        return self.anio_graduacion

    def visualizar(self):
        print("\n DATOS DE LA PERSONA")
        print("Nombre:", self.nombre)
        print("Fecha de nacimiento:", self.fecha_nacimiento)
        print("Año de graduacion:", self.anio_graduacion)

persona = Persona()

nombre = input("Ingrese el nombre: ")
fecha = input("Ingrese la fecha de nacimiento: ")
anio = int(input("Ingrese el año de graduacion: "))

persona.establecer_nombre(nombre)
persona.establecer_fecha(fecha)
persona.establecer_graduacion(anio)

persona.visualizar()
