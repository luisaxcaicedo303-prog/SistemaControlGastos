import json
import os 
from datetime import date, datetime
from opcion1 import registro_gasto, menu_categoria
from utils import pausar, limpiar 
from gestion_archivos import cargar_archivo, guardar_archivo

archivo = "presupuesto_categorias.json"

PRESUPUESTO_TOTAL = 2000000
lista_reporte = []
lista_gastos = cargar_archivo(archivo)


def reporte_presupuesto_actual():
    
    limpiar()
    lista = cargar_archivo("presupuesto_categorias.json.")
    inicio = input("Ingrese fecha inicial (YYYY-MM-DD): ")
    fin = input("Ingrese fecha final (YYYY-MM-DD): ")
    

    print("¿Donde quieres ver el reporte?")
    print("1. Ver en pantalla")
    print("2. Guardar en archivo JSON")    
             
    salida = input("Seleccione (1 o 2): ")
    
    # La "magia": buscamos el diccionario con el valor más alto en 'nuevo_gasto'
                     
    if salida == "1":
            limpiar() 
            print("\n" + "="*75)
            print(f"| {'FECHA':<12} | {'CATEGORÍA':<15} | {'DESCRIPCIÓN':<20} | {'VALOR':<12} |")
            print("=" * 75)
            
            for r in lista_reporte:
                fecha = r.get('fecha', 'N/A')
                cat = r.get('categoria', 'N/A')
                desc = r.get('descripcion', 'N/A')
                valor = r.get('nuevo_gasto', 0)
                
        
            categoria_mas_caro = max(lista, key=lambda x: x['categoria'])

    print("=======================================================")
    print("                ESTADÍSTICAS DE GASTO")
    print("=======================================================")
    print(f"La categoria con gasto más alto registrado es:")
    print(f"Descripción: {categoria_mas_caro['descripcion']}")
    print(f"Categoría:   {categoria_mas_caro['categoria']}")
    print(f"Fecha:       {categoria_mas_caro['fecha']}")
    print(f"Monto:       ${categoria_mas_caro['nuevo_gasto']:,.2f}")
    print("=======================================================")
    
    pausar()

    print("="*75)
    

    if salida == "2": 
        
            # Usamos un try aquí por si hay problemas de permisos al escribir el archivo
            
        try:
                with open("presupuesto_categorias.json", "w") as f:
                    json.dump(lista_reporte, f, indent=4)
                print("\n Se guardó como 'reporte_final.json'")

        except Exception as e:
                print(f"Error al guardar el archivo: {e}")

    
    
    
    
    

    
