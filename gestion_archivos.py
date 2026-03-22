import os
import json

def cargar_archivo(archivo):
    try:
        if os.path.exists(archivo):
            with open(archivo,"r") as e:
                return json.load(e)
        else:
            return []
    except (json.JSONDecodeError, IOError):
        # Si el archivo está vacío o dañado, devuelve una lista vacía para no romper el programa
        print(f"\n Error: El archivo {archivo} está dañado. Se iniciará una lista vacía.")
        return []
    

def guardar_archivo(archivo, gastos):
    try:
        with open (archivo, "w") as ve:
            json.dump(gastos, ve, indent=4)
    except IOError:
        print(f"\n Error: No se pudo escribir en el archivo {archivo}.")
    