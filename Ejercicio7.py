class Lista:
    def __init__(self, capacidad=5):
        self.elementos = []
        self.capacidad = capacidad

    def agregar(self, elemento):
        if not self.esta_llena():
            self.elementos.append(elemento)
            print("Elemento agregado:", elemento)
        else:
            print("La lista esta llena")

    def esta_vacia(self):
        return len(self.elementos) == 0

    def esta_llena(self):
        return len(self.elementos) == self.capacidad

    def visualizar(self):
        print("\nElementos de la lista:")

        for elemento in self.elementos:
            print(elemento)

    def mostrar_dobles(self):
        print("\nEl doble de cada elemento:")

        for elemento in self.elementos:
            print(elemento * 2)

lista = Lista()

print("La lista esta vacia:", lista.esta_vacia())

lista.agregar(10)
lista.agregar(20)
lista.agregar(30)
lista.agregar(40)
lista.agregar(50)

print("\nLa lista esta llena:", lista.esta_llena())

lista.visualizar()
lista.mostrar_dobles()
