# Evaluación Final - Fase 5: Problema 3 (Control de Inventario)
# Estudiante: Michell Malules Yarce
# Curso: Fundamentos de Programación (213022) - Grupo: 213022_167

# R1: Matriz de inventario [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
INVENTARIO = [
    ["ART-01", "Teclado mecánico", 4, 10],    # Por debajo del mínimo -> pedir 6
    ["ART-02", "Mouse inalámbrico", 15, 15],  # En el límite exacto -> pedir 0
    ["ART-03", "Monitor 24 pulgadas", 12, 8], # Por encima del mínimo -> pedir 0
    ["ART-04", "Cable HDMI", 2, 7],          # Por debajo del mínimo -> pedir 5
    ["ART-05", "Memoria USB 64GB", 20, 12],  # Por encima del mínimo -> pedir 0
]


def necesita_reabastecimiento(stock_actual: int, stock_minimo: int) -> bool:
    """R3: Evalúa si el stock actual es menor que el stock mínimo requerido."""
    return stock_actual < stock_minimo


def calcular_cantidad_a_pedir(stock_actual: int, stock_minimo: int) -> int:
    """R4: Calcula la cantidad exacta a pedir según el resultado de la evaluación de stock."""
    if necesita_reabastecimiento(stock_actual, stock_minimo):
        return stock_minimo - stock_actual
    return 0


def mostrar_lista_reabastecimiento(matriz_inventario: list) -> None:
    """R2 y R5: Recorre la matriz y muestra el nombre de cada artículo y la cantidad a pedir."""
    print("\n--- LISTADO DE REABASTECIMIENTO DE INVENTARIO ---")
    for articulo in matriz_inventario:  # R2: Recorre la matriz
        nombre_articulo = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]
        cantidad_a_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"Artículo: {nombre_articulo} | Cantidad a pedir: {cantidad_a_pedir}")  # R5


def main() -> None:
    mostrar_lista_reabastecimiento(INVENTARIO)


if __name__ == "__main__":
    main()
