import os 

def limpiar():
    os.system('cls' if os.name == 'nt' else 'clear')
    
def pausar():
    input("\n Presione enter para continuar")