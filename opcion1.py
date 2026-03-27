from datetime import date, datetime
from utils import pausar, limpiar 
import json
import os
from gestion_archivos import cargar_archivo, guardar_archivo

archivo = "Gasto_diario.json"
PRESUPUESTO_TOTAL = 2000000 # <-- Aquí defines el límite de tu "alcancía"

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
   
    # --- PARTE NUEVA: LÓGICA DE ALCANCIA ---
    lista_actual = cargar_archivo(archivo)
    gastos_acumulados = sum(g['nuevo_gasto'] for g in lista_actual)

    if gastos_acumulados + nuevo_gasto > PRESUPUESTO_TOTAL:
        print(f"\n[!] ALCANCÍA LLENA: No puedes gastar ${nuevo_gasto:,.0f}")
        print(f"Saldo disponible: ${PRESUPUESTO_TOTAL - gastos_acumulados:,.0f}")
        pausar()
        return # Esto corta la función y no deja seguir pidiendo categoría
    # ---------------------------------------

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
        # Nota: lista_actual ya fue cargada arriba en la validación
        # Agregamos el nuevo diccionario a esa lista
        lista_actual.append(gasto) 
        
        # Guardamos la lista actualizada
        guardar_archivo(archivo, lista_actual) 
        
        print("¡Gasto guardado exitosamente!")
        
        # Alerta opcional si se está llenando la alcancía
        if (gastos_acumulados + nuevo_gasto) > (PRESUPUESTO_TOTAL * 0.9):
            print("⚠️ ¡Atención! Has gastado más del 90% de tu presupuesto.")
            
        pausar()
        
    else:
        print("Registro cancelado.")
        pausar()