"""
Programa 1 de los ejercicios para calcular estadisticas descriptivas de un archivo con numeros.
Calculamos la media, mediana, moda, desviacion estandar y varianza.
"""

import sys
import time


def read_numbers_from_file(filename):
    """
    Lee los numeros del archivo y retorna una lista de numeros validos.

    Parametros:
        filename: ruta del archivo con los numeros

    Retorna:
        lista de numeros validos leidos del archivo
    """
    numbers = []
    try:
        with open(filename, "r", encoding="utf-8") as file:
            line_number = 0
            for line in file:
                line_number += 1
                line = line.strip()
                if line:  # saltamos lineas vacias
                    try:
                        number = float(line)
                        numbers.append(number)
                    except ValueError:
                        # imprimimos el error y en donde se encuentra el dato
                        print(
                            f"Dato invalido en linea {line_number}: "
                            f"'{line}' no es un numero valido"
                        )
    except FileNotFoundError:
        print(f"No se encontro el archivo '{filename}'")
        sys.exit(1)
    except IOError as e:
        print(f"Error al leer el archivo: {e}")
        sys.exit(1)

    return numbers


def calculate_mean(numbers):
    """
    Calcula la media (promedio) de una lista de numeros.

    Parametros:
        numbers: lista de numeros

    Retorna:
        valor de la media
    """
    if not numbers:
        return 0
    total = 0
    for num in numbers:
        total += num
    return total / len(numbers)


def calculate_median(numbers):
    """
    Calcula la mediana de una lista de numeros.

    Parametros:
        numbers: lista de numeros

    Retorna:
        valor de la mediana
    """
    if not numbers:
        return 0

    # ocupamos lo que es el algoritmo de bubble sort para ordenar la lista
    sorted_numbers = numbers[:]
    n = len(sorted_numbers)
    for i in range(n):
        for j in range(0, n - i - 1):
            if sorted_numbers[j] > sorted_numbers[j + 1]:
                sorted_numbers[j], sorted_numbers[j + 1] = (
                    sorted_numbers[j + 1],
                    sorted_numbers[j],
                )

    # calculamos la mediana
    if n % 2 == 0:
        median = (sorted_numbers[n // 2 - 1] + sorted_numbers[n // 2]) / 2
    else:
        median = sorted_numbers[n // 2]

    return median


def calculate_mode(numbers):
    """
    Calcula la moda de la lista de numeros del archivo.

    Parametros:
        numbers: lista de numeros

    Retorna:
        lista con el o los valores de la moda
    """
    if not numbers:
        return []

    # contamos la frecuencia de cada numero
    frequency = {}
    for num in numbers:
        if num in frequency:
            frequency[num] += 1
        else:
            frequency[num] = 1

    # frecuencia maxima
    max_frequency = 0
    for count in frequency.values():
        max_frequency = max(max_frequency, count)

    # ttodos los numeros con esa frecuencia
    modes = []
    for num, count in frequency.items():
        if count == max_frequency:
            modes.append(num)

    return modes


def calculate_variance(numbers, mean):
    """
    Calcula la varianza de los numeros.

    Parametros:
        numbers: lista de numeros
        mean: valor de la media

    Retorna:
        valor de la varianza
    """
    if not numbers:
        return 0

    sum_squared_diff = 0
    for num in numbers:
        diff = num - mean
        sum_squared_diff += diff * diff

    return sum_squared_diff / len(numbers)


def calculate_standard_deviation(variance):
    """
    Calcula la desviacion estandar a partir de la varianza.

    Parametros:
        variance: valor de la varianza

    Retorna:
        valor de la desviacion estandar
    """
    # se calcula la raiz cuadrada con el metodo de Newton
    if variance == 0:
        return 0

    x = variance
    epsilon = 0.00001
    while True:
        root = 0.5 * (x + (variance / x))
        if abs(root - x) < epsilon:
            break
        x = root

    return root


def format_results(stats_data):
    """
    Formatea los resultados como string.

    Parametros:
        stats_data: diccionario con los datos estadisticos

    Retorna:
        string con los resultados formateados
    """
    mode_str = ", ".join([str(m) for m in stats_data["mode"]])
    results = f"""Resultados de compute Statistics
========================================
Cantidad: {stats_data['count']}
Media: {stats_data['mean']}
Mediana: {stats_data['median']}
Moda: {mode_str}
Desviacion Estandar: {stats_data['std_dev']}
Varianza: {stats_data['variance']}

Tiempo de ejecucion: {stats_data['elapsed_time']:.6f} segundos
"""
    return results


def write_results_to_file(results, filename="StatisticsResults.txt"):
    """
    Guarda los resultados en un archivo.

    Parametros:
        results: string con los resultados
        filename: nombre del archivo de salida
    """
    try:
        with open(filename, "w", encoding="utf-8") as file:
            file.write(results)
        print(f"\nResultados guardados en el archivo: {filename}")
    except IOError as e:
        print(f"Error en el archivo: {e}")


def main():
    """Funcion principal que ejecuta el programa."""
    if len(sys.argv) < 2:
        sys.exit(1)

    filename = sys.argv[1]

    # medimos el tiempo
    start_time = time.time()

    # leemos los numeros del archivo que pedimos en txt
    print(f"Leyendo numeros de {filename}...")
    numbers = read_numbers_from_file(filename)

    if not numbers:
        print("Error: no se encontraron numeros validos en el archivo")
        sys.exit(1)

    print(f"Se hizo la lectura de {len(numbers)} numeros correctamente")

    # calculamos las estadisticas y las imprimimos
    print("Calculando estadisticas...")
    mean = calculate_mean(numbers)
    median = calculate_median(numbers)
    mode = calculate_mode(numbers)
    variance = calculate_variance(numbers, mean)
    std_dev = calculate_standard_deviation(variance)

    end_time = time.time()
    elapsed_time = end_time - start_time

    # mostramos resultados
    stats_data = {
        "mean": mean,
        "median": median,
        "mode": mode,
        "std_dev": std_dev,
        "variance": variance,
        "elapsed_time": elapsed_time,
        "count": len(numbers),
    }
    results = format_results(stats_data)
    print("\n" + results)

    # los mismos resultados se guardan en un archivo
    write_results_to_file(results)


if __name__ == "__main__":
    main()
