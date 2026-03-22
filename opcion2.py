import json
import os 
from datetime import date, datetime
from opcion1 import registro_gasto, menu_categoria
from utils import pausar, limpiar 
from gestion_archivos import cargar_archivo, guardar_archivo

archivo = "Gasto_diario.json"


def menu_listar(gastos): 
    
    while True:
        limpiar() 
        print ("""
=======================================================      
                 MENU LISTAR DE GASTOS 
=======================================================""")
        print("1. Ver todos los gastos")
        print("2. Filtrar por categoria")
        print ("3. Filtrar por rango")       
        print ("4. Regresar al menu principal")  
        print("""
=======================================================
                                """)
        
        
        try:
            opcion = int(input("\n Digite opcion:  "))
        except ValueError:
            print("\n[!] Error: Digite un numero valido.")
            pausar()
            continue # Reinicia el bucle del menú
    

        limpiar ()

        if opcion == 1: 
            
            lista_cargada=cargar_archivo(archivo)
            
            print(f"{'FECHA':<12} | {'CATEGORÍA':<15} | {'DESCRIPCIÓN':<20} | {'VALOR':>10}")
            print("-" * 65)

            for gasto in lista_cargada: # se extrae los datos de cada diccionario
                fecha = gasto.get('fecha', 'N/A')
                cat = gasto.get('categoria', 'N/A')
                desc = gasto.get('descripcion', 'N/A')
                valor = gasto.get('nuevo_gasto', 0)
                # se imprime la fila con el mismo formato

                print(f"{fecha:<12} | {cat:<15} | {desc:<20} | ${valor:>9.2f}")
                print("-" * 65)
            
            pausar() # Añadido para que alcances a ver la lista antes de que limpie
            
        elif opcion == 2:
            
            lista_cargada=cargar_archivo(archivo)
            print(menu_categoria)
            
            categoria_opcion = input("Ingrese la palabra de categoria que deseas filtrar: ")
            
            print (f"\nlos gastos de la categoria: {categoria_opcion.lower()}")
            
            encontrado = False
            
            for gasto in lista_cargada:
                # Comparamos la categoría (usamos .lower() para evitar errores de mayúsculas)
                
                if gasto["categoria"].lower() == categoria_opcion.lower():
                    
                    fecha = gasto.get('fecha', 'N/A')
                    cat = gasto.get('categoria', 'N/A')
                    desc = gasto.get('descripcion', 'N/A')
                    valor = gasto.get('nuevo_gasto', 0)
                    
                    print(f"{fecha:<12} | {cat:<15} | {desc:<20} | ${valor:>9.2f}")
                    encontrado = True
                    
            if not encontrado:
                print("No se encontraron gastos en esta categoría.")
            
            print("-" * 65)
            pausar() 
            limpiar()
            
        elif opcion == 3: 
            
            try:
                lista_cargada=cargar_archivo(archivo)
                
                fecha_inicio = input("Ingrese la fecha que deseas ver en formato YYYY-MM-DD: ")
                fecha_final = input("Ingrese fecha final en formato YYYY-MM-DD: ")
                 
                fecha_inicio_dt = datetime.strptime(fecha_inicio, "%Y-%m-%d")
                fecha_final_dt = datetime.strptime(fecha_final, "%Y-%m-%d")
                lista_filtra=[]
                
                for i in lista_cargada:
                    fecha_i_dt = datetime.strptime (i["fecha"],"%Y-%m-%d")
                    
                    #linea 95 cree una lista vacia que se va a ir filtrando con diccionarios que esten en el rango de la finicio y f final, si cumple el diccionario lo ingresa a la lista vacia
                    if fecha_inicio_dt <= fecha_i_dt and fecha_i_dt <= fecha_final_dt:
                        lista_filtra.append(i)
                    
                if lista_filtra:
                    print("\nGastos en el rango de fechas:")
                    print(f"{'FECHA':<12} | {'CATEGORÍA':<15} | {'DESCRIPCIÓN':<20} | {'VALOR':>10}")
                    print("-" * 65)
                    for diccionario in lista_filtra:
                        print(f"{diccionario['fecha']:<12} | {diccionario['categoria']:<15} | {diccionario['descripcion']:<20} | ${diccionario['nuevo_gasto']:>9.2f}")
                else:
                    print("No hay gastos en ese rango de fechas.")
                
                pausar()

            except ValueError:
                print("\n[!] Error: El formato de fecha debe ser YYYY-MM-DD (ejemplo: 2026-03-21).")
                pausar()
            
                                    
        elif opcion == 4:
            print("saliendo")
            break
                   

        

