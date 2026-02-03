"""
Programa 3 para contar la frecuencia de palabras en un archivo de texto.
Contamos las palabras distintas y cuantas veces aparece cada una.
"""

import sys
import time


def read_words_from_file(filename):
    """
    Lee palabras de un archivo y maneja errores.

    Parametros:
        filename: ruta del archivo con las palabras

    Retorna:
        lista de palabras leidas del archivo
    """
    words = []
    try:
        with open(filename, "r", encoding="utf-8") as file:
            line_number = 0
            for line in file:
                line_number += 1
                line = line.strip()
                if line:  # saltamos las lineas que estan vacias
                    # separamos la linea en palabras individuales por los espacios
                    line_words = line.split()
                    for word in line_words:
                        # limpiamos cada palabra quitando los signos de puntuacion
                        cleaned_word = clean_word(word)
                        if cleaned_word:
                            words.append(cleaned_word)
    except FileNotFoundError:
        print(f"Error: no se encontro el archivo '{filename}'")
        sys.exit(1)
    except IOError as e:
        print(f"Error al leer el archivo: {e}")
        sys.exit(1)

    return words


def clean_word(word):
    """
    Limpia una palabra pasandola a minusculas y quitando puntuacion.

    Parametros:
        word: palabra a limpiar

    Retorna:
        palabra limpia
    """
    # pasamos toda la palabra a minusculas para uniformar
    cleaned = word.lower()

    # quitamos la puntuacion comun que este al inicio y al final de la palabra
    punctuation = ".,;:!?\"'()[]{}—-"
    while cleaned and cleaned[0] in punctuation:
        cleaned = cleaned[1:]
    while cleaned and cleaned[-1] in punctuation:
        cleaned = cleaned[:-1]

    return cleaned


def count_word_frequency(words):
    """
    Cuenta cuantas veces aparece cada palabra.

    Parametros:
        words: lista de palabras

    Retorna:
        diccionario con las frecuencias
    """
    frequency = {}

    for word in words:
        if word in frequency:
            frequency[word] += 1
        else:
            frequency[word] = 1

    return frequency


def sort_frequency_dict(frequency):
    """
    Ordena el diccionario por frecuencia (de mayor a menor) y luego por palabra.

    Parametros:
        frequency: diccionario con frecuencias de palabras

    Retorna:
        lista de tuplas (palabra, cantidad) ordenada
    """
    # convertimos el diccionario a una lista de tuplas para poder ordenarlo
    freq_list = []
    for word, count in frequency.items():
        freq_list.append((word, count))

    # ocupamos lo que es el algoritmo de bubble sort para ordenar la lista
    # primero por la frecuencia de mayor a menor, y luego por orden alfabetico
    n = len(freq_list)
    for i in range(n):
        for j in range(0, n - i - 1):
            word1, count1 = freq_list[j]
            word2, count2 = freq_list[j + 1]

            # hacemos el ordenamiento por cantidad descendente y alfabetico
            if count1 < count2 or (count1 == count2 and word1 > word2):
                freq_list[j], freq_list[j + 1] = freq_list[j + 1], freq_list[j]

    return freq_list


def format_word_count_table(sorted_frequency):
    """
    Formatea los resultados del conteo como tabla.

    Parametros:
        sorted_frequency: lista de tuplas (palabra, cantidad)

    Retorna:
        string con la tabla formateada
    """
    header = f"{'Palabra':<30} {'Frecuencia':<10}\n"
    separator = "=" * 40 + "\n"

    table = header + separator

    for word, count in sorted_frequency:
        table += f"{word:<30} {count:<10}\n"

    return table


def format_results(sorted_frequency, elapsed_time, total_words, distinct_words):
    """
    Formatea todos los resultados.

    Parametros:
        sorted_frequency: lista de tuplas con frecuencias
        elapsed_time: tiempo de ejecucion
        total_words: total de palabras
        distinct_words: cantidad de palabras distintas

    Retorna:
        string con todos los resultados
    """
    results = f"""Resultados del Conteo de Palabras
==================================

Total de palabras: {total_words}
Palabras distintas: {distinct_words}

{format_word_count_table(sorted_frequency)}
Tiempo de ejecucion: {elapsed_time:.6f} segundos
"""
    return results


def write_results_to_file(results, filename="WordCountResults.txt"):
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
        print("Uso: python wordCount.py archivoConDatos.txt")
        sys.exit(1)

    filename = sys.argv[1]

    # medimos el tiempo que tarda en ejecutarse todo
    start_time = time.time()

    # leemos todas las palabras del archivo que pedimos en txt
    print(f"Leyendo palabras de {filename}...")
    words = read_words_from_file(filename)

    if not words:
        print("Error: no se encontraron palabras validas en el archivo")
        sys.exit(1)

    print(f"Se hizo la lectura de {len(words)} palabras correctamente")

    # contamos cuantas veces aparece cada palabra y las ordenamos
    print("Contando frecuencia de palabras...")
    frequency = count_word_frequency(words)
    sorted_frequency = sort_frequency_dict(frequency)

    # terminamos de medir cuanto tardo el programa
    end_time = time.time()
    elapsed_time = end_time - start_time

    # formateamos los resultados y los mostramos en pantalla
    results = format_results(sorted_frequency, elapsed_time, len(words), len(frequency))
    print("\n" + results)

    # guardmos todo en un archivo
    write_results_to_file(results)


if __name__ == "__main__":
    main()
