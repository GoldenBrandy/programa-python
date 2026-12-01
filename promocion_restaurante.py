"""
Fundamentos de Programación (213022) - Fase 5 - Evaluación Final POA
Problema 2: Promoción en el menú de un restaurante.

Estudiante: Juan Andrés Cortés Ramírez
Grupo: 213022A_2204

Descripción:
    El menú se guarda en una matriz donde cada fila es un producto con el
    formato [Nombre del producto, Categoría, Precio base]. El programa aplica
    un 15 % de descuento a los productos que pertenecen a la categoría
    objetivo y cuyo precio base es mayor que el umbral. A los demás les
    mantiene el precio base. Al final muestra el nombre, el precio base y el
    precio final de cada producto.
"""

# ---------------- Parámetros de la promoción ----------------
CATEGORIA_OBJETIVO = "Plato fuerte"   # categoría que recibe la promoción
UMBRAL_PRECIO = 30000                 # el precio base debe ser MAYOR a este valor
PORCENTAJE_DESCUENTO = 0.15           # 15 %

# ---------------- Datos iniciales: matriz del menú ----------------
# Columnas: 0 = nombre, 1 = categoría, 2 = precio base (pesos colombianos)
MENU = [
    ["Bandeja paisa", "Plato fuerte", 32000],
    ["Ajiaco santafereño", "Plato fuerte", 28000],
    ["Churrasco", "Plato fuerte", 45000],
    ["Patacón con hogao", "Entrada", 15000],
    ["Limonada de coco", "Bebida", 9000],
    ["Jugo natural", "Bebida", 7000],
    ["Postre tres leches", "Postre", 12000],
    ["Salmón a la plancha", "Plato fuerte", 52000],
]


def calcular_precio_final(categoria, precio_base):
    """Calcula el precio final de un producto según la promoción.

    Aplica el descuento solo si se cumplen las dos condiciones:
    la categoría es la categoría objetivo Y el precio base es mayor al umbral.

    Args:
        categoria (str): categoría del producto.
        precio_base (float): precio base del producto.

    Returns:
        float: precio final (con descuento si aplica, o el precio base).
    """
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO:
        return precio_base - (precio_base * PORCENTAJE_DESCUENTO)
    return precio_base


def formato_pesos(valor):
    """Devuelve un valor con formato de pesos colombianos, por ejemplo $32.000."""
    return "$" + f"{valor:,.0f}".replace(",", ".")


def mostrar_informe(menu):
    """Recorre la matriz del menú y muestra el precio base y el precio final.

    Args:
        menu (list): matriz con filas [nombre, categoría, precio base].

    Returns:
        int: cantidad de productos a los que se les aplicó la promoción.
    """
    print("=" * 70)
    print("   PROMOCIÓN DEL MENÚ - 15 % de descuento")
    print(f"   Categoría objetivo: {CATEGORIA_OBJETIVO} | Precio base mayor a {formato_pesos(UMBRAL_PRECIO)}")
    print("=" * 70)
    print(f"{'Producto':<22}{'Precio base':>14}{'Precio final':>14}   Promoción")
    print("-" * 70)

    con_promocion = 0
    for fila in menu:
        nombre = fila[0]
        categoria = fila[1]
        precio_base = fila[2]
        precio_final = calcular_precio_final(categoria, precio_base)

        if precio_final < precio_base:
            estado = "Sí (-15 %)"
            con_promocion += 1
        else:
            estado = "No"

        print(f"{nombre:<22}{formato_pesos(precio_base):>14}{formato_pesos(precio_final):>14}   {estado}")

    print("-" * 70)
    print(f"Productos con promoción: {con_promocion} de {len(menu)}")
    return con_promocion


if __name__ == "__main__":
    mostrar_informe(MENU)
