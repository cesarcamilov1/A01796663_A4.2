"""
Script para ejecutar las pruebas de los tres programas.
"""

import subprocess
import sys
import os


def run_command(command, description):
    """
    Ejecuta un comando y muestra los resultados.

    Parametros:
        command: comando a ejecutar
        description: descripcion del comando
    """
    print(f"\n{'-'*60}")
    print(f"Prueba: {description}")
    print(f"Comando: {command}\n")

    try:
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True,
            check=False
        )

        if result.stdout:
            print(result.stdout)
        if result.stderr:
            print("Error:", result.stderr)

        if result.returncode == 0:
            print(f"[OK] {description}")
        else:
            print(f"[FALLO] {description} (codigo: {result.returncode})")

        return result.returncode == 0

    except Exception as e:
        print(f"[ERROR] {e}")
        return False


def main():
    """Funcion principal que ejecuta todas las pruebas."""
    print("\n" + "="*60)
    print("PRUEBAS AUTOMATIZADAS - ACTIVIDAD 4.2")
    print("="*60)

    # nos movemos a la carpeta de programas para ejecutar desde ahi
    programs_dir = os.path.join(os.path.dirname(__file__), "..", "Programas")
    test_files_dir = os.path.join(os.path.dirname(__file__), "..", "Archivos_Prueba")
    os.chdir(programs_dir)

    # rutas de archivos de prueba
    test_numbers = os.path.join(test_files_dir, "test_numbers.txt")
    test_convert = os.path.join(test_files_dir, "test_convert.txt")
    test_words = os.path.join(test_files_dir, "test_words.txt")

    tests = [
        # verificamos que compilen
        ("python -m py_compile compute_statistics.py",
         "Compilar compute_statistics.py"),
        ("python -m py_compile convert_numbers.py",
         "Compilar convert_numbers.py"),
        ("python -m py_compile word_count.py",
         "Compilar word_count.py"),

        # ejecutamos cada programa con sus archivos de prueba
        (f"python compute_statistics.py {test_numbers}",
         "Ejecutar compute_statistics.py"),
        (f"python convert_numbers.py {test_convert}",
         "Ejecutar convert_numbers.py"),
        (f"python word_count.py {test_words}",
         "Ejecutar word_count.py"),

        # verificamos que se crearon los archivos de resultados
        ("python -c \"import os; exit(0 if os.path.exists('StatisticsResults.txt') else 1)\"",
         "Verificar StatisticsResults.txt"),
        ("python -c \"import os; exit(0 if os.path.exists('ConvertionResults.txt') else 1)\"",
         "Verificar ConvertionResults.txt"),
        ("python -c \"import os; exit(0 if os.path.exists('WordCountResults.txt') else 1)\"",
         "Verificar WordCountResults.txt"),
    ]

    passed = 0
    failed = 0

    for command, description in tests:
        if run_command(command, description):
            passed += 1
        else:
            failed += 1

    # resumen
    print("\n" + "="*60)
    print("RESUMEN")
    print("="*60)
    print(f"Total: {passed + failed} | Pasaron: {passed} | Fallaron: {failed}")
    print("="*60)

    if failed == 0:
        print("\nTodas las pruebas pasaron correctamente.")
        return 0
    print(f"\n{failed} prueba(s) fallaron.")
    return 1


if __name__ == "__main__":
    sys.exit(main())