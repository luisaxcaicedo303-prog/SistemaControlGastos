import opcion2
import gestion_archivos
from opcion1 import registro_gasto 
from opcion3 import calcular_gastos
from opcion4 import reporte_gasto
from utils import pausar, limpiar
from opcion5 import reporte_presupuesto_actual


if __name__ == "__main__":

    gastos = gestion_archivos.cargar_archivo("Gasto_diario.json")

    while True:
        limpiar()
        print("""
======================================================= 
                MENU CONTROL DE GASTOS     
======================================================= 
""")
        print("1. Registrar nuevo gasto")
        print("2. Listar gastos")
        print("3. Calcular total de gasto")
        print("4. Generar reporte de gasto")
        print("5. Reporte de presupuesto")
        print("6. Salir")
        print("""  
=======================================================
            """)
        
        try:
            opcion = int(input("\nDigite la opcion: "))
            
            if opcion == 1:
                registro_gasto()
            elif opcion == 2:
                opcion2.menu_listar(gastos)
            elif opcion == 3:
                # Si en opcion3.py tu función se llama calcular_gastos
                calcular_gastos() 
            elif opcion == 4:
                # ESTA ES LA LÍNEA CLAVE
                reporte_gasto() 
            
            elif opcion ==5: 
                 reporte_presupuesto_actual()
                    
            elif opcion == 6:
                limpiar()
                print("\n" + "="*50)
                print("   ¡Gracias por usar el Control de Gastos!   ")
                print("           Saliendo del programa...          ")
                print("="*50 + "\n")
                break # Esto detiene el while y cierra el programa
            
            else:
                print("Opcion no valida.")
                pausar()
                
        except ValueError:
            print("Por favor, ingrese un numero valido.")
            pausar()