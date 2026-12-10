class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

    def precio_con_iva(self):
        return self.precio * 1.19

    def mostrar(self):
        print(f"{self.nombre}: {self.precio_con_iva()} pesos con IVA")


cafe = Producto("Café", 2500)
te = Producto("Té", 1800)

cafe.mostrar()
te.mostrar()