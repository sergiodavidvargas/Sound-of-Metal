class Producto:
    def __init__(self,ID_Producto, Nombre_producto, Categoría, Precio):
        self.id_producto = ID_Producto
        self.nombre_producto = Nombre_producto
        self.categoria = Categoría
        self.precio = Precio

    def __str__(self):
        return(
            f"[{self.id_producto} {self.nombre_producto}]\n"
            f"Categoría:  {self.categoria}\n"
            f"Precio:  {self.precio}\n"
        )