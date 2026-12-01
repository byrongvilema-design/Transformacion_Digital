def calcular_promedio(numeros):
    """Calcula la media aritmética de una lista de números.

    Args:
        numeros (list): Lista no vacía de números enteros o decimales.

    Returns:
        float: Promedio de los valores de la lista.

    Raises:
        ValueError: Si la lista está vacía.
    """
    # Evitar una división por cero.
    if len(numeros) == 0:
        raise ValueError("La lista no puede estar vacía.")

    # Sumar los valores y dividirlos entre la cantidad de datos.
    promedio = sum(numeros) / len(numeros)
    return promedio


if __name__ == "__main__":
    # Lista de ejemplo.
    datos = [10, 20, 30, 40, 50]
    resultado = calcular_promedio(datos)
    print("El promedio es:", resultado)
