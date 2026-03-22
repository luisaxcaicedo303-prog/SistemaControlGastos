import json
import os 
from utils import limpiar, pausar 
from datetime import date, datetime, timedelta
from gestion_archivos import cargar_archivo

mes_names = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio", 
             "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"]

archivo = "Gasto_diario.json"

def calcular_gastos(): 
    
    print("""
======================================================= 
                CALCULAR TOTAL DE GASTOS     
======================================================= 
""")
    print("1. Calcular total diario")
    print("2. Calcular total semana")
    print("3. Calcular total mensual")
    print("4. Regresar al menu principal")
    
    
    try:
        opcion = int(input("Digite opcion: "))
    except ValueError:
        print("\n[!] Error: Debe ingresar un numero (1-4).")
        pausar()
        return
    # ------------------------------------------

    limpiar()
    
    if opcion == 1: 
        try:
            lista_cargada = cargar_archivo("Gasto_diario.json")
            fecha_calcular = input("Ingrese fecha del dia que deseas mirar en formato YYYY-MM-DD: ")
            total_dia = 0.0
            encontrado = False
            
            for gasto in lista_cargada:
                if gasto["fecha"] == fecha_calcular:
                    total_dia += gasto["nuevo_gasto"]
                    encontrado = True
                    
            if encontrado:
                print(f"Total de gastos el {fecha_calcular}: ${total_dia:.2f}")
            else:
                print(f"No hay gastos registrados el {fecha_calcular}")
            pausar()

        except Exception as e:
            print(f"\n Error al procesar la fecha: {e}")
            pausar()
    
    elif opcion == 2: 
        
        try:
            lista_cargada = cargar_archivo("Gasto_diario.json")
            fecha_inicio = input("Ingrese fecha del lunes en formato YYYY-MM-DD: ")
            fecha_final = input("Ingrese fecha del domingo en formato YYYY-MM-DD: ")
            
            fecha_inicio_dt = datetime.strptime(fecha_inicio, "%Y-%m-%d")
            fecha_final_dt = datetime.strptime(fecha_final, "%Y-%m-%d")
            total_semana = 0.0
            encontrado = False
            
            for i in lista_cargada:
                fecha_i_dt = datetime.strptime(i["fecha"], "%Y-%m-%d")
                if fecha_inicio_dt <= fecha_i_dt <= fecha_final_dt:
                    total_semana += i["nuevo_gasto"]
                    encontrado = True
                    
            if encontrado:
                print(f"Total de gastos desde {fecha_inicio} hasta {fecha_final}: ${total_semana:.2f}")
            else:
                print(f"No hay gastos registrados en el rango {fecha_inicio} - {fecha_final}")
            pausar()
        except ValueError:
            print("\n  Error: Formato de fecha incorrecto (YYYY-MM-DD).")
            pausar()
    
    elif opcion == 3:
        
        try:
            print("""
    DIGITE EL MES:
    01.Enero 
    02.Febrero 
    03.Marzo  
    04.Abril 
    05.Mayo  
    06.Junio
    07.Julio 
    08.Agosto 
    09.Sept   
    10.Octubre 
    11.Noviembre
    12.Diciembre
        """)
            mes = input("Digite el numero del mes ej: 01, 02, 03... 12: ")  
        
            dias_mes = [31,28,31,30,31,30,31,31,30,31,30,31]  
            año = input(" Ingrese el año: ")
            
           
            inicio = año + "-" + mes + "-01"  #el -1 resta una posicion de la lista
            fin_dia = dias_mes[int(mes)-1] # sIRVE PARA SABER CUANTOS DIAS TIENE EL MES INGRESADO SE RESTA -1 PARA ADPTARSE A LA POSICION DE LA LISTA
            fin = año + "-" + mes + "-" + str(fin_dia) # se convierte en un str para adaptarse al formato de fecha
            
            lista_gastos = cargar_archivo("Gasto_diario.json")
            total = 0
            
            for gasto in lista_gastos:
                fecha = gasto["fecha"]
                if fecha >= inicio and fecha <= fin: # para que no pase la fecha limite de inicio y de fin 
                    total += gasto["nuevo_gasto"]
            
            print(f"TOTAL MES {mes}: ${total:.2f}")
            pausar()

        except (ValueError, IndexError):
            print("\n[!] Error: Mes o año no validos.")
            pausar()

    if opcion == 4: 
        return