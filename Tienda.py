import csv
from Producto import Producto

class Tienda:
    def __init__(self):
        self.PRODUCTOS = []
        self.cargar_productos()

    def cargar_productos (self):
        with open('Productos_musicales.csv', 'r',encoding= "utf-8") as csvfile:
            lector = csv.DictReader(csvfile)

            for elemento in lector:
                producto = Producto(
                    ID_Producto = elemento['ID'],
                    Nombre_producto = elemento['Producto'],
                    Categoría = elemento['Categoría'],
                    Precio = float(elemento['Precio']),
                )
                self.PRODUCTOS.append(producto)

    def mostrar_catalogo (self):
        for prod in self.PRODUCTOS:
            print(prod)