import json
from utils import limpiar, pausar 
from datetime import date, datetime
from gestion_archivos import cargar_archivo

archivo = "Gasto_diario.json"

def reporte_gasto(): 
    limpiar()
    print("""
======================================================= 
                GENERAR REPORTE DE GASTOS     
======================================================= 
""")
    print("1. Reporte Diario (Hoy)")
    print("2. Reporte Semanal (Rango)")
    print("3. Reporte Mensual")
    print("4. Regresar al menu principal")
    

    try:
        opcion = int(input("\n Digite opcion: "))

    except ValueError:
        print("\n Error: Digite un numero valido (1-4).")
        pausar()
        return
    
    limpiar()

    if opcion == 4:
        return
    
    lista_gastos = cargar_archivo(archivo)
    lista_reporte = [] # Nuestra  lista vacia para filtrar
    hoy = str(date.today()) 

    try:
        if opcion == 1:
            for gasto in lista_gastos:     
                if gasto["fecha"] == hoy:  #Si la fecha del gasto es igual a la de hoy
                    lista_reporte.append(gasto)

        elif opcion == 2:
            inicio = input("Ingrese fecha inicial (YYYY-MM-DD): ")
            fin = input("Ingrese fecha final (YYYY-MM-DD): ")
            for gasto in lista_gastos:
                if gasto["fecha"] >= inicio and gasto["fecha"] <= fin:
                    lista_reporte.append(gasto)

        elif opcion == 3:
            mes = input("Digite el numero del mes (01-12): ")
            dias_mes = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
            anio = input("Ingrese el año: ")
            inicio = anio + "-" + mes + "-01"
            fin_dia = dias_mes[int(mes)-1]
            fin = anio + "-" + mes + "-" + str(fin_dia)
            for gasto in lista_gastos:
                if gasto["fecha"] >= inicio and gasto["fecha"] <= fin:
                    lista_reporte.append(gasto)

    except (ValueError, IndexError):
        print("\n Error: Verifique que la fecha o el mes sean correctos.")
        pausar()
        return
    

    if len(lista_reporte) > 0:     #Verificamos si encontramos algo, si la canasta está vacía no tiene sentido preguntar dónde guardarla.
        print(f"Se encontraron {len(lista_reporte)} registros.")
        print("¿Donde quieres ver el reporte?")
        print("1. Ver en pantalla")
        print("2. Guardar en archivo JSON")
        
        salida = input("Seleccione (1 o 2): ")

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
                
                # si la descripción es muy larga, la corta para que no rompa la tabla
                if len(desc) > 20:
                    desc = desc[:17] + "..."
                
                print(f"| {fecha:<12} | {cat:<15} | {desc:<20} | ${valor:<11.2f} |")

            print("="*75)

        elif salida == "2":
            # Usamos un try aquí por si hay problemas de permisos al escribir el archivo
            try:
                with open("reporte_final.json", "w") as f:
                    json.dump(lista_reporte, f, indent=4)
                print("\n Se guardó como 'reporte_final.json'")

            except Exception as e:
                print(f"Error al guardar el archivo: {e}")

    else:
        print("No hay datos para esa selección.")

    pausar()