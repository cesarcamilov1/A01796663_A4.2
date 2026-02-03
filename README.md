
# Actividad 4.2 Ejercicio de programación 1

Este repositorio contiene y cumple con lso objetivos de los 3 ejercicios de programación: Compute
statistics, Converter, Count Words, mismos ejercicios cumplen con el estándar de codificación **PEP-8** y validados mediante análisis estático con **Pylint**, ademas se incluye una breve descripción de lo que se hizo, asi como la estructura del contenido.

---

## Notas

Cada uno de los programas se ejecuta desde la terminal. Aunque si es mas practico se puede usar alguna extension de VSCODE para correr el codigo con interfaz grafica.

Todas las pruebas aqui documentadas se probaron en un entorno de prueba de Windows 11, Fedora 43, y MacOS Tahoe.

Cualquier duda, o comentario es bien recibido para mejorar el codigo. Se agregan SS para lo que son las pruebas de test y Pylint, mismas que las podras encontrar en la parte inferior de este archivo.

---

## Datos de entrega

* **Nombre:** Cesar Camilo
* **Materia:** Pruebas de software y aseguramiento de la calidad.
* **Profesor:** Dr. Gerardo Padilla Zárate
* **Fecha:** 1 de febrero 2026
---

## Resultados usando Pylint

### Programa 1: compute_statistics.py
![Pylint compute_statistics](src/resultados_capturas/compute_statistics_captura_pylint%20.png)

### Programa 2: convert_numbers.py
![Pylint convert_numbers](src/resultados_capturas/convert_numbers_captura_pylint.png)

### Programa 3: word_count.py
![Pylint word_count](src/resultados_capturas/word_count_captura_pylint.png)

### Test
![Test](src/resultados_capturas/captura_test.png)

---

## Caracteristicas

### Programa 1: computeStatistics.py
| Programming Exercise | Description | Practice | Test Cases and Evidence |
|----------|------------|--------|--------|
| Compute statistics | Req1. The program shall be invoked from a command line. The program shall receive a file as parameter. The file will contain a list of items (presumable numbers). | • Control structures | Record the execution. Use files included in the assignment. |
| | Req 2. The program shall compute all descriptive statistics from a file containing numbers. The results shall be print on a screen and on a file named *StatisticsResults.txt*. **All computation MUST be calculated using the basic algorithms, not functions or libraries.** | • Console Input output | |
| | The descriptive statistics are mean, median, mode, standard deviation, and variance. | • Mathematical computation | |
| | Req 3. The program shall include the mechanism to handle invalid data in the file. Errors should be displayed in the console and the execution must continue. | • File management | |
| | Req 4. The name of the program shall be computeStatistics.py | • Error handling | |
| | Req 5. The minimum format to invoke the program shall be as follows: python computeStatistics.py fileWithData.txt | | |
| | Req 6. The program shall manage files having from hundreds of items to thousands of items. | | |
| | Req 7. The program should include at the end of the execution the time elapsed for the execution and calculus of the data. This number shall be included in the results file and on the screen. | | |
| | Req 8. Be compliant with PEP8. | | |

### Programa 2: convertNumbers.py
| Programming Exercise | Description | Practice | Test Cases and Evidence |
|----------|------------|--------|--------|
| Converter | Req1. The program shall be invoked from a command line. The program shall receive a file as parameter. The file will contain a list of items (presumable numbers). | • Control structures | Record the execution. Use files included in the assignment. |
| | Req 2. The program shall convert the numbers to binary and hexadecimal base. The results shall be print on a screen and on a file named *ConvertionResults.txt*. **All computation MUST be calculated using the basic algorithms, not functions or libraries.** | • Console Input output | |
| | Req 3. The program shall include the mechanism to handle invalid data in the file. Errors should be displayed in the console and the execution must continue. | • Error Handling | |
| | Req 4. The name of the program shall be convertNumbers.py | | |
| | Req 5. The minimum format to invoke the program shall be as follows: python convertNumbers.py fileWithData.txt | | |
| | Req 6. The program shall manage files having from hundreds of items to thousands of items. | | |
| | Req 7. The program should include at the end of the execution the time elapsed for the execution and calculus of the data. This number shall be included in the results file and on the screen. | | |
| | Req 8. Be compliant with PEP8. | | |

### Programa 3: wordCount.py
| Programming Exercise | Description | Practice | Test Cases and Evidence |
|----------|------------|--------|--------|
| Count Words | Req1. The program shall be invoked from a command line. The program shall receive a file as parameter. The file will contain a words (presumable between spaces). | • Control structures | Record the execution. Use files included in the assignment. |
| | Req 2. The program shall identify all distinct words and the frequency of them (how many times the word "X" appears in the file). The results shall be print on a screen and on a file named *WordCountResults.txt*. **All computation MUST be calculated using the basic algorithms, not functions or libraries.** | • Console Input output | |
| | Req 3. The program shall include the mechanism to handle invalid data in the file. Errors should be displayed in the console and the execution must continue. | • Error Handling | |
| | Req 4. The name of the program shall be wordCount.py | • String manipulation | |
| | Req 5. The minimum format to invoke the program shall be as follows: python wordCount.py fileWithData.txt | | |
| | Req 6. The program shall manage files having from hundreds of items to thousands of items. | | |
| | Req 7. The program should include at the end of the execution the time elapsed for the execution and calculus of the data. This number shall be included in the results file and on the screen. | | |
| | Req 8. Be compliant with PEP8. | | |

---

## Requisitos Previos

Para ejecutar estos programas necesitas:

1. **Python 3.x** instalado.
2. Librería **Pylint**

Si no tienes Pylint instalado, ejecutas:

```bash
pip install pylint

```

---

## Estructura de Archivos

```
src/
│
├── Programas/
│   ├── compute_statistics.py
│   ├── convert_numbers.py
│   └──  word_count.py
│
├── Archivos_Prueba/
│   ├── test_numbers.txt
│   ├── test_convert.txt
│   ├── test_words.txt
│
├── Resultados/
│   ├── StatisticsResults.txt
│   ├── ConvertionResults.txt
│   └── WordCountResults.txt
│
├── resultados_capturas/
│   ├── compute_statistics_captura_pylint.png
│   ├── convert_numbers_captura_pylint.png
│   └── word_count_captura_pylint.png
│
├── test/
│   ├── test.py
```

---


## Pruebas y Calidad

Siguiendo los criterios de evaluación se verifico que los códigos cumplen con el estándar PEP-8 y no presentan errores.

Ejecuta los siguientes comandos para generar los resultados de cada uno de los programas

```bash
# programa 1 - compute_statistics
python3 compute_statistics.py ../Archivos_Prueba/test_numbers.txt

# Programa 2 - convert_numbers
python3 convert_numbers.py ../Archivos_Prueba/test_convert.txt

# Programa 3 - word_count
python3 word_count.py ../Archivos_Prueba/test_words.txt

```

Se puede verificar la calidad del código ejecutando los siguientes comandos.

```bash
# Prueba del programa 1 - compute_statistics - con pylint
python -m pylint compute_statistics.py

# Programa 2 - convert_numbers - con pylint
python -m pylint convert_numbers.py

# Programa 3 - word_count - con pylint
python -m pylint word_count.py

```

Para ejecutar los 3 programas y verificar lo que se pide, puedes hacer uso del archivo de /test/test.py para verficarlos con el siguiente comando:

```bash
python3 test.py
```

---

## Material de Apoyo

Se ocuparon los recursos brindados para la actividad como referencia para el cumplimiento de calidad y buenas prácticas:

* **PEP 8 – Style Guide for Python Code**
* [https://peps.python.org/pep-0008/](https://www.google.com/search?q=https://peps.python.org/pep-0008/)


* **Python Tutorial**
* [https://docs.python.org/3/tutorial/index.html](https://www.google.com/search?q=https://docs.python.org/3/tutorial/index.html)


* **Tutorial de PyLint**
* [https://www.youtube.com/watch?v=fFY5103p5-c](https://www.google.com/search?q=https://www.youtube.com/watch%3Fv%3DfFY5103p5-c)


# Gracias