"""
MARIA FERNANDA ESCARRAGA DE LA ROSA
EJERCICIO 2
PROGRAMA FUNDAMENTOS DE PROGRAMACIÓN
"""
# ============================================================
# Problema 2: Gestión de precios de un menú de restaurante
# Materia: Fundamentos de Programación
# ============================================================

# Creamos la matriz del menú.
# La matriz es una lista de listas (cada lista interna es una fila).
# Cada fila tiene la forma: [Nombre del Producto, Categoría, Precio Base]
menu = [                                          # Inicio de la matriz (lista de productos)
    ["Hamburguesa", "Comida", 25000],             # Producto 1: categoria Comida
    ["Pizza", "Comida", 30000],                   # Producto 2: categoria Comida
    ["Gaseosa", "Bebida", 5000],                  # Producto 3: categoria Bebida
    ["Jugo Natural", "Bebida", 8000],             # Producto 4: categoria Bebida
    ["Helado", "Postre", 12000],                  # Producto 5: categoria Postre
    ["Torta de Chocolate", "Postre", 18000]       # Producto 6: categoria Postre
]                                                 # Fin de la matriz


# Creamos el módulo (función) que calcula el precio final de un producto.
# Recibe: el producto (una fila), la categoria objetivo y el umbral de precio.
def calcular_precio_final(producto, categoria_objetivo, umbral):   # Definicion de la funcion
    categoria = producto[1]            # Guardamos la categoria del producto (posicion 1 de la fila)
    precio_base = producto[2]          # Guardamos el precio base del producto (posicion 2 de la fila)

    # Comprobamos si se cumplen LAS DOS condiciones al mismo tiempo (por eso usamos "and"):
    # 1) que la categoria sea igual a la categoria objetivo
    # 2) que el precio base sea mayor que el umbral definido
    if categoria == categoria_objetivo and precio_base > umbral:   # Condicion de la promocion
        # Si se cumple, aplicamos el 15% de descuento.
        # Multiplicamos por 0.85 porque al quitar el 15% queda el 85% del precio.
        precio_final = precio_base * 0.85                          # Calculamos el precio con descuento
    else:                                                          # Si NO se cumplen las condiciones
        precio_final = precio_base                                 # El precio final queda igual al precio base

    return precio_final                # Devolvemos el precio final para usarlo fuera de la funcion


# Definimos los datos de la promocion (variables que controlan la logica de negocio).
categoria_objetivo = "Comida"          # Categoria a la que se le aplicara la promocion
umbral = 20000                         # Solo se aplica descuento si el precio base es mayor a este valor

# Mostramos un titulo para que la salida se vea ordenada.
print("===== MENU DEL RESTAURANTE =====")   # Imprime el encabezado
print()                                      # Imprime una linea en blanco

# Recorremos la matriz producto por producto usando un ciclo for.
for producto in menu:                        # "producto" toma el valor de cada fila de la matriz
    # Llamamos a la funcion para obtener el precio final de este producto.
    precio_final = calcular_precio_final(producto, categoria_objetivo, umbral)  # Usamos el modulo

    print("Producto:", producto[0])          # Mostramos el nombre del producto (posicion 0)
    print("  Precio Base: $", producto[2])   # Mostramos el precio base (posicion 2)
    print("  Precio Final: $", precio_final) # Mostramos el precio final calculado
    print()                                  # Linea en blanco para separar cada producto