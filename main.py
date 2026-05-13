from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk


from Tienda import Tienda
from carrito_sencillo import Carrito
from Memoria import Memoria

FONT_NAME = "OUTFIT"
RED_BG = "#a21b15"
PIEL = "#fdb98a"
ROJO2 = "#910A0F"
WHITE = "#FFFFFF"
GREY = "#2d2e31"
LIGHT_YELLOW = "#eeecb9"
AZUL = "#fdb98a"

class App:
    def __init__(self,):
        try:
            from ctypes import windll
            windll.shcore.SetProcessDpiAwareness(1)
        except:
            pass  # no es Windows, ignora


        #Crear la ventana principal
        self.ventana_principal = Tk()
        self.ventana_principal.title("SOUND OF METAL")
        self.ventana_principal.geometry("1200x700")
        self.ventana_principal.config(background=RED_BG)


        #Crear la tienda, el carrito y la memoria
        self.sound_of_metal = Tienda()
        self.mi_carrito = Carrito()
        self.memoria_carrito = Memoria()


        #Cargar el carrito de la memoria
        self.memoria_carrito.cargar(carrito = self.mi_carrito, productos = self.sound_of_metal.PRODUCTOS)

        #Atributos necesarios y Construir la Interfáz
        self.logo = None
        self.foto_fondo = None
        self.entrada_busqueda = None
        self.display_productos = None
        self.tarjetas_frame = None
        self.tarjetas_carrito_frame = None
        self.texto_articulos = None
        self.texto_precio = None
        self.frame_para_carrito = None
        self.carrito_frame = None
        self.seccion_carrito = None
        self.display_carrito = None
        self.tarjetas_carrito_prueba = None
        self.construir_ui()

    # ======================== Métodos para los productos ========================

    def mostrar_tarjetas(self, lista):
        """Recibe una lista de objetos tipo Producto"""

        #Destruir cada tarjeta presente con un FOR loop
        for tarjeta in self.tarjetas_frame.winfo_children():
            tarjeta.destroy()
        #Mostrar todas las tarjetas en la lista de objetos
        for i, item in enumerate(lista):
            #Crear frame de la tarjeta
            tarjeta = Frame(self.tarjetas_frame, background=WHITE, padx = 5, pady = 10, relief="flat", border = 1, highlightthickness=1, highlightbackground=WHITE)
            tarjeta.grid(row = (i // 3), column = (i % 3), padx = 0, pady = 5)

            #Creamos los textos y botón por cada tarjeta
            nombre_en_tarjeta = Label(tarjeta, text = item.nombre_producto, font = (FONT_NAME, 12, "bold"),bg = WHITE, foreground = "Black", wraplength = 180,justify = "left",width=20)
            categoria_en_tarjeta = Label(tarjeta, text=item.categoria, font=(FONT_NAME, 9, "italic"), bg=WHITE, foreground= RED_BG, wraplength=180)
            precio_en_tarjeta = Label(tarjeta, text=f"${item.precio:,.2f} MXN", font=(FONT_NAME, 12), bg=WHITE, fg=ROJO2)
            boton_agregar_carrito = Button(tarjeta, text="Agregar al carrito", font=(FONT_NAME,10),foreground="Black", relief="flat", highlightthickness=0,highlightbackground=WHITE,

                                           #Función agregar_al_carrito al presionar el botón
                                           command=self.agregar_al_carrito(producto=item))

            #Packear tarjeta con la información y botón
            nombre_en_tarjeta.pack(anchor = "w")
            categoria_en_tarjeta.pack(anchor="center")
            precio_en_tarjeta.pack(anchor="center",pady=(4, 0))
            boton_agregar_carrito.pack(anchor="center",pady=(8, 0))

        #Calcula el tamaño de la barra de scroll dependiendo del tamaño del contenido
        self.ventana_principal.after(100, self.calcular_scroll)

    def calcular_scroll(self):
        self.display_productos.configure(scrollregion=self.display_productos.bbox("all"))

    def filtrar(self):
        #Tomamos el input en la casilla de entrada y se formatea para su uso
        texto = self.entrada_busqueda.get().lower().strip()

        #Verificación si la casilla de búsqueda está vacía
        if texto != "":

            #Si texto en la casilla de busqueda, creamos una nueva lista de productos "resultado"
            resultado = []

            #For loop para comparar cada producto dentro de nuestra tienda
            for producto in self.sound_of_metal.PRODUCTOS:

                #Si el producto o categoría coincide con el texto, se agrega el producto a la lista "resultado
                if texto in producto.nombre_producto.lower() or texto in producto.categoria.lower():
                    resultado.append(producto)

        #Si no hay texto se muestran todos los productos de la tienda
        else:
            resultado = self.sound_of_metal.PRODUCTOS

        #Actualizar las tarjetas mostradas con nuestra nueva lista "resultado"
        self.mostrar_tarjetas(resultado)


    # ======================== Métodos para el carrito ========================

    def calcular_scroll_carrito(self):
        self.display_carrito.configure(scrollregion=self.display_carrito.bbox("all"))

    def agregar_al_carrito(self, producto):
        """Usa los métodos de la clase Carrito para agregar el objeto clase Producto ingresado al carrito y actualiza la interfaz"""
        def funcion_agregar():
            self.mi_carrito.agregar(producto)
            self.memoria_carrito.guardar(self.mi_carrito)
            self.actualizar_carrito()

        return funcion_agregar

    def actualizar_carrito(self):
        """Metodo que crea las tarjetas de los objetos agregados al carrito"""
        #Se destruyen todas las tarjetas anteriores
        for tarjeta in self.tarjetas_carrito_prueba.winfo_children():
            tarjeta.destroy()

        #Reseteamos los totales
        total = 0.0
        total_items = 0

        #If/Else para verificar si hay objetos en el carrito
        if len(self.mi_carrito.items) == 0:
            #Si el carrito está vacío sólo creamos una etiqueta que diga carrito vacío
            carrito_vacio = Label(self.tarjetas_carrito_prueba, text="Tu carrito está vacío",font=(FONT_NAME, 11, "bold"), bg=GREY, fg=WHITE,)
            # Línea espaciadora
            linea_espaciadora= Frame(self.tarjetas_carrito_prueba, bg=GREY, height=30)

            #Packear
            linea_espaciadora.pack()
            carrito_vacio.pack()
        else:
            for key,value in self.mi_carrito.items.items():
                producto = value["Producto"].nombre_producto
                categoria = value["Producto"].categoria
                cantidad = value["cantidad"]
                precio = value["Producto"].precio
                subtotal =  precio * cantidad
                total += subtotal
                total_items += cantidad

                #Creamos una nueva tarjeta del producto
                producto_en_carrito = Frame(self.tarjetas_carrito_prueba, background=GREY)
                producto_en_carrito.pack(pady=2)

                #Nombre del producto en carrito
                nombre_corto = producto[:24] + ("…" if len(producto) > 24 else "")
                carrito_nombre = Label(self.tarjetas_carrito_prueba, text=nombre_corto,font=(FONT_NAME, 9, "bold"), bg=GREY, fg=PIEL)

                #Categoría del producto en carrito
                carrito_categoria = Label(self.tarjetas_carrito_prueba, text=categoria,font=(FONT_NAME, 8), bg=GREY, fg=WHITE)

                #Precio del producto en carrito + subtotal
                carrito_precio = Label(self.tarjetas_carrito_prueba, text=f'{cantidad} × ${precio:,.2f}  =  ${subtotal:,.2f} MXN',font=(FONT_NAME, 9), bg=GREY, fg=WHITE)

                #Botón de eliminar del carrito
                eliminar_del_carrito = Button(self.tarjetas_carrito_prueba, text="Eliminar", font=(FONT_NAME, 8),bg=RED_BG, fg="black", relief="flat",highlightbackground=GREY,
                                              #Comando conectado usando la función quitar_del_carrito()
                                              command=self.quitar_del_carrito(key))


                #Línea para dividir productos
                linea_entre_productos = Frame(self.tarjetas_carrito_prueba, bg=WHITE, height=1)

                #Packear cada tarjeta
                carrito_nombre.pack(anchor="w")
                carrito_categoria.pack(anchor="w")
                carrito_precio.pack(anchor="w")
                eliminar_del_carrito.pack(anchor="center")

                #Línea separadora
                linea_entre_productos.pack(fill="x",pady=2)

        #Actualizar los textos finales
        self.texto_articulos.config(text=f"Artículos: {total_items} ")
        self.texto_precio.config(text=f"Total: ${total:,.2f} MXN")

        #Volver a calcular área de scroll
        self.ventana_principal.after(100, self.calcular_scroll_carrito)

    def quitar_del_carrito(self, id_producto):
        """Metodo que elimina item el carrito"""
        def eliminar_item():
            self.mi_carrito.quitar(id_producto)
            self.memoria_carrito.guardar(carrito=self.mi_carrito)
            self.actualizar_carrito()
        return eliminar_item

    def finalizar_compra(self):
        """Metodo que entrega tu ticket y limpia el carrito."""

        if self.mi_carrito.items != {}:
            #Se crea una nueva ventana "recibo" que aparezca sobre la ventana principal
            recibo = Toplevel(self.ventana_principal)
            recibo.title("Ticket")

            #Calculamos el tamaño de la ventana dependiendo del número de items
            num_items = len(self.mi_carrito.items)
            alto = 290 + (num_items * 26)
            recibo.geometry(f"300x{alto}")
            recibo.config(background=WHITE)

            # Añadímos palabra recibo
            palabra_recibo = Label(recibo, text="----------------------------------- | Recibo | -----------------------------------", font=("Courier", 8 ), background=WHITE,
                                  foreground="black")

            # Packeamos palabra recibo
            palabra_recibo.pack(pady=3)

            #Añadimos el logo al recibo
            logo_recibo = Canvas(recibo, background=RED_BG, highlightthickness=0, height=50, width=50)
            logo_recibo.create_image(25, 25, image=self.logo)

            #Añadímos el nombre de la tienda al recibo
            titulo_recibo = Label(recibo, text="SOUND OF METAL", font=(FONT_NAME, 20, "bold"), background=WHITE,foreground="black")

            #Packeamos el nombre y el logo
            titulo_recibo.pack(fill="x",pady=2)
            logo_recibo.pack(pady=5)

            # Definir totales para el recibo
            total = 0.0
            total_items = 0

            #Usamos un loop para crear un item por línea
            for key,value in self.mi_carrito.items.items():
                #Extraemos el nombre, cantidad, y precio de cada producto, generando un subtotal
                nombre = value["Producto"].nombre_producto
                cantidad = value["cantidad"]
                precio = value["Producto"].precio
                subtotal = precio * cantidad

                #Suma de totales para el recibo
                total += subtotal
                total_items += cantidad

                #Línea de separación
                linea_recibo = Frame(recibo,bg=GREY, height=1)

                #Texto de especificaciones de cada producto en el recibo
                texto_recibo = Label(recibo, text=f"| {cantidad} |    .............    ${subtotal:,.2f} ............ {nombre}  ", font=(FONT_NAME, 9),bg=WHITE, fg="black")


                #Packear la línea y el texto de cada item
                linea_recibo.pack(fill="x", pady=2, padx=5)
                texto_recibo.pack(padx=5,pady=2, anchor="w")

            #Línea de separación final
            linea_recibo = Frame(recibo, bg=GREY, height=1)
            linea_recibo.pack(fill="x", pady=2, padx=5)

            #Crear y packear texto con totales de artículos
            articulos_recibo = Label(recibo, text=f"Artículos: {total_items} ", font=(FONT_NAME, 10), bg=WHITE, fg="black")
            articulos_recibo.pack()

            # Crear y packear texto con costo total
            precio_recibo = Label(recibo, text=f"Total: ${total:,.2f} MXN", font=(FONT_NAME, 14, "bold"),bg=WHITE, fg="black")
            precio_recibo.pack()

            #IVA
            calculo_iva = total * 0.16
            iva= Label(recibo, text=f"IVA: ${calculo_iva:,.2f}", bg=WHITE, fg="black", font=(FONT_NAME, 10,))
            iva.pack(pady=5, padx=5)

            #Texto "Gracias por su compra"
            gracias= Label(recibo,text="Gracias por su compra.",bg=WHITE, fg="black", font=(FONT_NAME,9, "bold"))
            gracias.pack(pady=10, padx=5)

            #Botón de listo que utiliza el metodo terminar_compra() para terminar
            listo = Button(recibo, text="Listo", font=(FONT_NAME, 14), highlightthickness=0, highlightbackground=WHITE, background=WHITE,command=self.terminar_compra(recibo))
            listo.pack(pady=15, padx=5)

        else:
            pass

    def terminar_compra(self,ventana_recibo):
        """Metodo que resetea el carrito y cierra la ventana de recibo"""
        def confirmar():
            #Se usa clear() para eliminar los items del diccionario
            self.mi_carrito.items.clear()

            #Se actualiza la memoria del carrito para que también esté vacío
            self.memoria_carrito.guardar(self.mi_carrito)

            # Actualiza el carrito, ahora vacío
            self.actualizar_carrito()

            #Cierra la ventana de recibo
            ventana_recibo.destroy()



        return confirmar

    # ======================== UI ========================

    def construir_ui(self):

        #Creamos la Label con una imagen y la colocamos en la ventana
        imagen_fondo = Image.open("fondo1.png")
        imagen_fondo = imagen_fondo.resize((1200, 700), Image.Resampling.LANCZOS)
        self.foto_fondo = ImageTk.PhotoImage(imagen_fondo)
        foto_fondo = Label(self.ventana_principal, image = self.foto_fondo)
        foto_fondo.place(x=0, y=0, relwidth=1, relheight=1)


        # ---------------------------------------------------------------------------------------------------------------
        #CABECERA -- Frame
        cabecera = Frame(self.ventana_principal, pady=5, height=160, width=800, background=RED_BG)
        cabecera.pack(side ="top", pady=20)
        cabecera.pack_propagate(flag=False)

        #Creamos Canvas para el logo
        logo_canvas = Canvas(cabecera, background=WHITE, highlightthickness=0, height=50, width=50)
        imagen_logo = Image.open("new_logo.png")
        imagen_logo = imagen_logo.resize((50, 50), Image.Resampling.LANCZOS)
        self.logo = ImageTk.PhotoImage(imagen_logo)
        logo_canvas.create_image(25, 25, image=self.logo)

        #Creamos los 2 labels para el Título y Subtitulo
        titulo = Label(cabecera, text="SOUND OF METAL", font=(FONT_NAME, 40, "bold"), background=RED_BG, foreground=WHITE)
        subtitulo = (Label(cabecera, text="Todo para tu música", font=(FONT_NAME, 20), background=RED_BG, fg=PIEL))

        #Packeamos los títulos y el logo
        logo_canvas.pack()
        titulo.pack()
        subtitulo.pack()


        #---------------------------------------------------------------------------------------------------------------
        #FILTROS Y BÚSQUEDA -- Frame
        cuadro_busqueda = Frame(self.ventana_principal,bg=GREY, padx=10,pady=5,height=30, width=900)
        cuadro_busqueda.pack(side="top", padx=(0,216))

        #Creamos el texto, el cuadro de entrada y botón de buscar
        texto_buqueda = Label(cuadro_busqueda, text="Buscar productos:", font=(FONT_NAME, 14), fg=WHITE, bg=GREY, padx=10)
        self.entrada_busqueda = Entry(cuadro_busqueda, width=30, font=(FONT_NAME, 14), highlightthickness=0, bg=WHITE, fg="black",)
        boton_busqueda = Button(cuadro_busqueda, text="Buscar", font=(FONT_NAME, 14), highlightthickness=0, highlightbackground=GREY, background=WHITE,
                                command= self.filtrar
                                )


        #Ponemos con grid, cuadro de entrada y botón
        texto_buqueda.grid(row=0, column=1, padx=7)
        self.entrada_busqueda.grid(row=0, column=2)
        boton_busqueda.grid(row=0, column=3, padx=(6,38), pady=5)


        # ---------------------------------------------------------------------------------------------------------------
        #CUERPO -- Frame
        cuerpo_frame = Frame(self.ventana_principal, bg=GREY, height=400, width=800)
        cuerpo_frame.pack(side="top", pady=(0,10),padx=15)
        cuerpo_frame.pack_propagate(False)

        #
        #____________________________ Panel Productos -- Frame ____________________________
        #
        seccion_productos = Frame(cuerpo_frame, bg=WHITE, height=400, width=600)
        seccion_productos.grid(row=0, column=0, )

        #____________________________ Canvas Productos -- Canvas ____________________________
        self.display_productos = Canvas(seccion_productos, bg=WHITE, highlightthickness=0, height=400, width=600,)
        self.display_productos.pack_propagate(False)


        #Crear el contenedor para las tarjetas y su ventana que las muestra -- Frame
        self.tarjetas_frame = Frame(self.display_productos, bg=WHITE, height=350, width=550, padx=30, pady=5)
        self.display_productos.create_window((0,0),window=self.tarjetas_frame,anchor="nw")

        #Detección y función de scrollwheel
        self.display_productos.bind("<MouseWheel>", lambda event: self.display_productos.yview_scroll(-int(event.delta), "units"))

        #Scrollbar
        scrollbar_productos = ttk.Scrollbar(seccion_productos, orient='vertical', command=self.display_productos.yview)
        self.display_productos.config(yscrollcommand=scrollbar_productos.set)
        self.calcular_scroll()

        #Packeamos el canvas y su scrollbar
        self.display_productos.pack(side="left",fill="both",expand=True)
        scrollbar_productos.pack(side="right", fill="y")


        #
        # ________________________________________________________
        #


        #
        # ____________________________ Panel Carrito -- Frame ____________________________
        #
        self.seccion_carrito = Frame(cuerpo_frame, bg=GREY, width=200, height=400)
        self.seccion_carrito.grid(row=0, column=1, sticky="nsew")
        self.seccion_carrito.pack_propagate(False)

        # Título
        etiqueta_carrito = Label(self.seccion_carrito, text="Mi Carrito", font=(FONT_NAME, 20), foreground=WHITE,background=GREY)
        etiqueta_carrito.pack(anchor="w", padx=10, pady=10)

        #Frame donde irá el canvas del carrito y su scrollbar -- Frame
        self.frame_para_carrito = Frame(self.seccion_carrito, bg=GREY)
        self.frame_para_carrito.pack(fill="both",)

        #Crear el canvas para los elementos del carrito -- Canvas
            #(Aquí se define el tamaño de la ventana con la altura height)
        self.display_carrito = Canvas(self.frame_para_carrito,bg=GREY,height=260,width=180, highlightthickness=0)
        self.display_carrito.pack_propagate(False)

        #Creamos el frame y la ventana donde se ubicarán nuestras tarjetas y el scrollbar
        self.tarjetas_carrito_prueba = Frame(self.display_carrito, bg=GREY, width=200, highlightthickness=0,)
        self.display_carrito.create_window((0,0),window=self.tarjetas_carrito_prueba,anchor="center")

        #Scrollbar para el carrito con su función que calcula el tamaño del scroll
        scrollbar_carrito = ttk.Scrollbar(self.frame_para_carrito, orient='vertical', command=self.display_carrito.yview)
        self.display_carrito.config(yscrollcommand=scrollbar_carrito.set)
        self.calcular_scroll_carrito()

        #Packear Frame, display del carrito y su scroll
        self.display_carrito.pack(side="left",fill="both", expand=True)
        scrollbar_carrito.pack(side="right", fill="y")

        #Línea separadora
        linea = Frame (self.seccion_carrito, bg=WHITE, height=2)
        linea.pack(fill="both", padx=15)

        #Resumen productos y resumen precio
        self.texto_articulos = Label(self.seccion_carrito, text="Artículos: 0", font=(FONT_NAME, 10), bg=GREY, fg=WHITE)
        self.texto_precio = Label(self.seccion_carrito, text="Total: $0.00 MXN",font=(FONT_NAME, 14, "bold"), bg=GREY, fg=WHITE)

        #Botón Finalizar compra
        boton_finalizar = Button(self.seccion_carrito, text="Finalizar compra",font=(FONT_NAME, 12, "bold"), bg=GREY, fg="black", relief="flat", pady=8,command=self.finalizar_compra)


        #Packear resumen y Finalizar compra
        self.texto_articulos.pack()
        self.texto_precio.pack()
        boton_finalizar.pack()


        #
        # ________________________________________________________
        #

        #........................................................................
        #.................................... INICIALIZAR .............................
        #........................................................................
        #Tarjetas
        self.mostrar_tarjetas(self.sound_of_metal.PRODUCTOS)

        #Cargar carrito y actualizar
        self.memoria_carrito.cargar(carrito=self.mi_carrito,productos=self.sound_of_metal.PRODUCTOS)
        self.actualizar_carrito()

        #Mainloop
        self.ventana_principal.mainloop()


if __name__ == '__main__':


    app = App()

