class Persona:
    def __init__(self):
        self.nombre = ""
        self.fecha_nacimiento = ""
        self.profesion = ""

    def establecer_nombre(self, nombre):
        self.nombre = nombre

    def establecer_fecha(self, fecha):
        self.fecha_nacimiento = fecha

    def establecer_profesion(self, profesion):
        self.profesion = profesion

    def obtener_nombre(self):
        return self.nombre

    def obtener_fecha(self):
        return self.fecha_nacimiento

    def obtener_profesion(self):
        return self.profesion

    def visualizar(self):
        print("\n DATOS DE LA PERSONA")
        print("Nombre:", self.nombre)
        print("Fecha de nacimiento:", self.fecha_nacimiento)
        print("Profesion:", self.profesion)

persona = Persona()

nombre = input("Ingrese el nombre: ")
fecha = input("Ingrese la fecha de nacimiento: ")
profesion = input("Ingrese la profesion: ")

persona.establecer_nombre(nombre)
persona.establecer_fecha(fecha)
persona.establecer_profesion(profesion)

persona.visualizar()
