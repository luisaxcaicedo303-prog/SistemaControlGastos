from datetime import date, datetime
from utils import pausar, limpiar 
import json
import os
from gestion_archivos import cargar_archivo, guardar_archivo
archivo = "Gasto_diario.json"


menu_categoria = ("""\n 
    
======================================================= 
                SELECCIONE CATEGORIA:
=======================================================
1. Comida
2. Transporte
3. Arriendo
4. Otros
======================================================= 
                      """)

def registro_gasto():
   
    limpiar() 
    
    print ("""
=======================================================
                REGISTRAR NUEVO GASTO
=======================================================
    Ingrese la informacion del gasto:      """)
    
    try:
        nuevo_gasto = float(input("Ingrese valor:  ")) 
    except ValueError:
        print("\n[!] Error: El valor debe ser un numero.")
        pausar()
        return # Regresa al menu si hay error
   
    
    limpiar()
    #LLAMAR EL MENU DE CATEGORIA
    print(menu_categoria)
    
    
    try:
       
        eleccion = int(input())
        
        if eleccion == 1:
            categoria = "comida"
        elif eleccion == 2:
            categoria = "transporte"
        elif eleccion == 3:
            categoria = "arriendo"
        else:
            categoria = "otros"
            
    except ValueError:
        print("\n[!] Error: Seleccione una opcion valida (1-4).")
        pausar()
        return
   

    limpiar()  
    descripcion = input("Ingrese descripcion: ")
    fecha = date.today()
    fecha_texto = fecha.strftime("%Y-%m-%d")
    
    
    gasto = {
    "nuevo_gasto" : nuevo_gasto, 
    "categoria" : categoria,
    "descripcion" : descripcion,
    "fecha" : fecha_texto      
    }
    
    limpiar()
    
    print ("""
=======================================================
                REGISTRAR NUEVO GASTO
=======================================================
""")
    print (f"Monto: ${nuevo_gasto:,.0f}")
    print(f"Categoría: {categoria}")
    print(f"Descripción: {descripcion}")
    print(f"Fecha: {fecha_texto}")
    

 # MENÚ CONFIRMACIÓN
    confirm = input("\nIngrese 'S' para guardar o 'C' para cancelar: ").upper()
    
    if confirm == 'S':
        # Cargamos los datos actuales del archivo
        lista_actual = cargar_archivo(archivo) 
        
        # Agregamos el nuevo diccionario a esa lista
        lista_actual.append(gasto) 
        
        # Guardamos la lista actualizada
        guardar_archivo(archivo, lista_actual) 
        
        print("¡Gasto guardado exitosamente!")
        pausar()
        
    else:
        print("Registro cancelado.")
        pausar()