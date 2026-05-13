class Carrito:
    """Formato de Carrito.items:
    {"Producto:}
    """
    def __init__(self):
        self.items= {}

    def agregar(self,new_item):
        if new_item.id_producto not in self.items:
            self.items[new_item.id_producto] = {"Producto":new_item,"cantidad":1}

        else:
            self.items[new_item.id_producto]["cantidad"] += 1

    def quitar(self,id_producto):
        if self.items[id_producto]["cantidad"] > 1:
            self.items[id_producto]["cantidad"] -= 1
        else:
            del self.items[id_producto]

    def mostrar(self):
        subtotal = 0
        for key,value in self.items.items():
            print (f"{key},{value['Producto']}"
                   f",{value['cantidad']}")

            #Sumatoria de cada producto y suma a un subtotal
            subtotal_item = value['Producto'].precio * value['cantidad']
            subtotal += subtotal_item
        print(f'Total: {subtotal}')

    def calcular_total(self):
        total = 0
        for value in self.items.values():
            costo_por_item = value['Producto'].precio * value['cantidad']
            total += costo_por_item
        return total
