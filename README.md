# 🎸 Sound of Metal — Carrito de Compras

Aplicación de carrito de compras para una tienda de instrumentos musicales, desarrollada en Python con enfoque en Programación Orientada a Objetos (POO).

## Descripción

Sound of Metal es un proyecto escolar que implementa un carrito de compras con dos versiones:

- **Versión con interfaz gráfica** — construida con Tkinter
- **Versión de consola** — interacción por terminal, ideal para pruebas y modificaciones rápidas

El catálogo cuenta con 100 productos musicales organizados por categorías, con precios entre $70 y $1,000 MXN. Los productos se cargan desde un archivo CSV y el carrito se guarda con persistencia en JSON.

## Características

- Catálogo de 100 instrumentos y accesorios musicales
- Búsqueda por nombre y categoría 
- Agregar y eliminar productos del carrito
- Persistencia del carrito entre sesiones (JSON)
- Interfaz gráfica con imagen de fondo, logo y scrollbar
- Ventana de recibo al finalizar la compra
- Versión de consola con menú interactivo

## Estructura del proyecto

```
sound-of-metal/
├── Producto.py              # Clase Producto
├── Tienda.py                # Clase Tienda — carga el catálogo desde CSV
├── carrito_sencillo.py      # Clase Carrito — lógica del carrito
├── Memoria.py               # Clase Memoria — persistencia en JSON
├── App.py                   # Interfaz gráfica con Tkinter
├── basic_app.py             # Versión consola sin interfaz gráfica
├── Productos_musicales.csv  # Catálogo de 100 productos
├── carrito_memoria.json     # Carrito guardado (se genera automáticamente)
├── new_logo.png             # Logo de la tienda
└── fondo1.png               # Imagen de fondo
```

## Clases

### `Producto`
Representa un producto del catálogo.
- Atributos: `id_producto`, `nombre_producto`, `categoria`, `precio`
- Método `__str__` para impresión formateada

### `Tienda`
Maneja el catálogo completo de productos.
- Carga los 100 productos automáticamente desde el CSV al instanciarse
- Métodos: `cargar_productos()`, `mostrar_catalogo()`

### `Carrito`
Maneja los productos seleccionados por el usuario.
- Almacena productos en un diccionario `{id: {"Producto": obj, "cantidad": int}}`
- Métodos: `agregar()`, `quitar()`, `mostrar()`, `calcular_total()`

### `Memoria`
Maneja la persistencia del carrito en JSON.
- Métodos: `guardar()`, `cargar()`
- Maneja `FileNotFoundError` automáticamente en la primera ejecución

### `App`
Interfaz gráfica construida con Tkinter.
- Integra todas las clases anteriores
- Métodos: `construir_ui()`, `mostrar_tarjetas()`, `actualizar_carrito()`, `finalizar_compra()`

## Instalación

### Requisitos
- Python 3.x
- Pillow (para imágenes en la interfaz gráfica)

```bash
pip install Pillow
```

### Ejecución

**Versión con interfaz gráfica:**
```bash
python App.py
```

**Versión de consola:**
```bash
python basic_app.py
```

## Uso — Versión consola

```
=== SOUND OF METAL ===
  [1] Ver catálogo
  [2] Buscar por nombre
  [3] Buscar por categoría
  [4] Filtrar por precio
  [5] Agregar al carrito
  [6] Ver carrito
  [7] Quitar del carrito
  [8] Finalizar compra
  [0] Salir
```

## Notas de compatibilidad

- El CSV se lee con encoding `utf-8` para compatibilidad entre Mac y Windows
- La fuente utilizada es **Outfit** — si no está instalada en el sistema, Tkinter usará una fuente alternativa

## Tecnologías

- Python 3
- Tkinter (interfaz gráfica)
- Pillow (manejo de imágenes)
- CSV (catálogo de productos)
- JSON (persistencia del carrito)

## Autor

David — Proyecto escolar para la materia de Programación Orientada a Objetos
