import json

class Memoria:
    """Formato de Memoria.datos:
    {
    ID:{
        "Cantidad": int}
    }"""
    def guardar(self,carrito):
        """Key es el id y value un diccionario con cantidad de items"""
        datos = {}
        for key,value in carrito.items.items():
            datos[key] = {"cantidad":value['cantidad']}

        with open("carrito_memoria.json", "w", encoding="utf-8") as file:
            json.dump(datos, file)

    def cargar(self, carrito,productos):
        """Abre el archivo 'carrito_memoria.json' para ver si hay un archivo de datos. Accede al carrito.items, reescribiendo los productos y cantidades en el formato adecuado'"""
        try:
            with open("carrito_memoria.json", "r", encoding="utf-8") as file:
                datos = json.load(file)
                for key,value in datos.items():
                    for prod_obj in productos:
                        if prod_obj.id_producto == key:
                            carrito.items[key] = {"Producto":prod_obj,"cantidad":value['cantidad']}

        except FileNotFoundError:
            pass



