# Fase 5 – Evaluación Final POA · Fundamentos de Programación (UNAD)

**Problema 2: Promoción en el menú de un restaurante**
Estudiante: Juan Andrés Cortés Ramírez · Grupo 213022A_2204

## ¿Qué hace el programa?
El menú del restaurante se guarda en una matriz con el formato
`[Nombre del producto, Categoría, Precio base]`. El programa aplica un **15 % de descuento**
a los productos que cumplen **las dos** condiciones:

1. Pertenecen a la categoría objetivo: **«Plato fuerte»**.
2. Su precio base es **mayor a $30.000**.

Si no se cumplen las dos, se mantiene el precio base. Al final muestra el nombre,
el precio base y el precio final de cada producto, y cuántos recibieron la promoción.

## Cómo ejecutarlo
```bash
python promocion_restaurante.py
```
No necesita librerías externas (Python 3.8 o superior).

## Estructura del código
| Elemento | Tipo | Función |
|---|---|---|
| `MENU` | Matriz (lista de listas) | 8 productos de 4 categorías |
| `calcular_precio_final()` | Función | Aplica la regla de negocio y retorna el precio final |
| `formato_pesos()` | Función | Da formato de pesos colombianos ($32.000) |
| `mostrar_informe()` | Procedimiento | Recorre la matriz con un ciclo `for` y muestra el informe |

## Resultado
Reciben la promoción: Bandeja paisa ($32.000 → $27.200), Churrasco ($45.000 → $38.250)
y Salmón a la plancha ($52.000 → $44.200). El Ajiaco es plato fuerte, pero su precio
($28.000) no supera el umbral, así que conserva su precio.
