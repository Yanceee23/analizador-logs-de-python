import re
from datetime import datetime


def fechaI(fecha):
    try:
        datetime.strptime(fecha, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def analizar_linea(line):
    patronES = r"^\[(INFO|WARNING|ERROR)\]\s+(\d{4}-\d{2}-\d{2})?\s*(.*)$"
    coincidencia = re.match(patronES, line.strip())

    if not coincidencia:
        return {
            "valida": False,
            "severidad": None,
            "tiene_fecha_valida": False
        }

    severidad = coincidencia.group(1)
    fechAS = coincidencia.group(2)
    mensaje = coincidencia.group(3).strip()

    if not mensaje:
        return {
            "valida": False,
            "severidad": severidad,
            "tiene_fecha_valida": False
        }

    tiene_fecha_valida = fechAS is not None and fechaI(fechAS)

    return {
        "valida": True,
        "severidad": severidad,
        "tiene_fecha_valida": tiene_fecha_valida
    }


def analizA(ruta):
    total_eventos = 0
    conteo_severidad = {
        "INFO": 0,
        "WARNING": 0,
        "ERROR": 0
    }
    lineas_mal_formateadas = 0
    lineas_sin_fecha_valida = 0

    try:
        with open(ruta, "r", encoding="utf-8") as archivo:
            for numero_linea, linea in enumerate(archivo, start=1):
                if not linea.strip():
                    lineas_mal_formateadas += 1
                    continue

                resultado = analizar_linea(linea)

                if not resultado["valida"]:
                    lineas_mal_formateadas += 1
                    continue

                total_eventos += 1
                conteo_severidad[resultado["severidad"]] += 1

                if not resultado["tiene_fecha_valida"]:
                    lineas_sin_fecha_valida += 1

    except FileNotFoundError:
        print("Error: el archivo no fue encontrado.")
        return

    print("\nResumen del analisis")
    print("--------------------")
    print(f"Total de eventos validos: {total_eventos}")
    print(f"Eventos INFO: {conteo_severidad['INFO']}")
    print(f"Eventos WARNING: {conteo_severidad['WARNING']}")
    print(f"Eventos ERROR: {conteo_severidad['ERROR']}")
    print(f"Lineas mal formateadas o incompletas: {lineas_mal_formateadas}")
    print(f"Lineas sin fecha valida: {lineas_sin_fecha_valida}")


def main():
    ruta = input("Ingrese la ruta del archivo de logs a analizar: ").strip().strip('"')
    analizA(ruta)


if __name__ == "__main__":
    main()