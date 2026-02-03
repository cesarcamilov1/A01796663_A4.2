"""
Programa 2 para convertir numeros a formato binario y hexadecimal.
Leer los numeros decimales de un archivo.
"""

import sys
import time


def read_numbers_from_file(filename):
    """
    Lee numeros de un archivo y maneja datos invalidos.

    Parametros:
        filename: ruta del archivo con los numeros

    Retorna:
        lista de enteros validos leidos del archivo
    """
    numbers = []
    try:
        with open(filename, "r", encoding="utf-8") as file:
            line_number = 0
            for line in file:
                line_number += 1
                line = line.strip()
                if line:  # saltamos las lineas que estan vacias
                    try:
                        number = int(float(line))
                        numbers.append(number)
                    except ValueError:
                        print(
                            f"Error: dato invalido en linea {line_number}: "
                            f"'{line}' no es un numero valido"
                        )
    except FileNotFoundError:
        print(f"Error: no se encontro el archivo '{filename}'")
        sys.exit(1)
    except IOError as e:
        print(f"Error al leer el archivo: {e}")
        sys.exit(1)

    return numbers


def decimal_to_binary(number):
    """
    Convierte un numero decimal a binario con el algoritmo clasico.

    Parametros:
        number: numero decimal a convertir

    Retorna:
        representacion binaria como string
    """
    if number == 0:
        return "0"

    # manejamos los numeros negativos por separado
    is_negative = False
    if number < 0:
        is_negative = True
        number = abs(number)

    binary = ""
    while number > 0:
        remainder = number % 2
        binary = str(remainder) + binary
        number = number // 2

    if is_negative:
        binary = "-" + binary

    return binary


def decimal_to_hexadecimal(number):
    """
    Convierte un numero decimal a hexadecimal con el algoritmo clasico.

    Parametros:
        number: numero decimal a convertir

    Retorna:
        representacion hexadecimal como string
    """
    if number == 0:
        return "0"

    # manejamos los numeros negativos por separado
    is_negative = False
    if number < 0:
        is_negative = True
        number = abs(number)

    hex_digits = "0123456789ABCDEF"
    hexadecimal = ""

    while number > 0:
        remainder = number % 16
        hexadecimal = hex_digits[remainder] + hexadecimal
        number = number // 16

    if is_negative:
        hexadecimal = "-" + hexadecimal

    return hexadecimal


def format_conversion_table(conversions):
    """
    Formatea las conversiones como una tabla.

    Parametros:
        conversions: lista de tuplas (decimal, binario, hexadecimal)

    Retorna:
        string con la tabla formateada
    """
    header = f"{'Decimal':<15} {'Binario':<35} {'Hexadecimal':<15}\n"
    separator = "=" * 65 + "\n"

    table = header + separator

    for decimal, binary, hexadecimal in conversions:
        table += f"{decimal:<15} {binary:<35} {hexadecimal:<15}\n"

    return table


def format_results(conversions, elapsed_time, count):
    """
    Formatea todos los resultados.

    Parametros:
        conversions: lista de tuplas con las conversiones
        elapsed_time: tiempo de ejecucion
        count: cantidad de conversiones

    Retorna:
        string con todos los resultados formateados
    """
    results = f"""Resultados de Conversion de Numeros
====================================

Total de numeros convertidos: {count}

{format_conversion_table(conversions)}
Tiempo de ejecucion: {elapsed_time:.6f} segundos
"""
    return results


def write_results_to_file(results, filename="ConvertionResults.txt"):
    """
    Guarda los resultados en un archivo.

    Parametros:
        results: string con los resultados
        filename: nombre del archivo de salida
    """
    try:
        with open(filename, "w", encoding="utf-8") as file:
            file.write(results)
        print(f"\nResultados guardados en {filename}")
    except IOError as e:
        print(f"Error al escribir en el archivo: {e}")


def main():
    """Funcion principal que ejecuta el programa."""
    if len(sys.argv) < 2:
        print("Uso: python convertNumbers.py archivoConDatos.txt")
        sys.exit(1)

    filename = sys.argv[1]

    # medimos el tiempo que tarda en ejecutarse todo
    start_time = time.time()

    # leemos los numeros del archivo que pedimos en txt
    print(f"Leyendo numeros de {filename}...")
    numbers = read_numbers_from_file(filename)

    if not numbers:
        print("Error: no se encontraron numeros validos en el archivo")
        sys.exit(1)

    print(f"Se hizo la lectura de {len(numbers)} numeros correctamente")

    # convertimos todos los numeros a binario y hexadecimal
    print("Convirtiendo numeros...")
    conversions = []
    for number in numbers:
        binary = decimal_to_binary(number)
        hexadecimal = decimal_to_hexadecimal(number)
        conversions.append((number, binary, hexadecimal))

    # terminamos de medir cuanto tardo el programa
    end_time = time.time()
    elapsed_time = end_time - start_time

    # formateamos los resultados y los mostramos en pantalla
    results = format_results(conversions, elapsed_time, len(numbers))
    print("\n" + results)

    # guardamos en un archivo todos los resultados
    write_results_to_file(results)


if __name__ == "__main__":
    main()
