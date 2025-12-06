
# JUEGO DE LA SERPIENTE

# MENU DE INICIO

import random

opcion_salir = 3

opciones = int(input("Opciones:\n1. Jugar\n2. Ver Reglas\n3. Salir\nIngrese una opcion: "))

while (opciones != opcion_salir):
   

    if (opciones == 1):
        print("Serpiente Moviendose")
        
        # OPCION JUGAR
        
        serpiente = 1
        
        puntaje = 0
        
        tecla_pausa = "p"

        controles = input("Ingrese w, a, s, d, p: ")
        

        while controles != tecla_pausa:
            
            if controles == "w":
                print("SERPIENTE🐍 ↑")
                
                # SE GENERA COMIDA               
                manzana = random.randint(1, 10)

                if manzana == 10:
                    serpiente = serpiente + 1
                    puntaje = puntaje + 100
                    print(" *CRECE*\nPUNTAJE: %s " % str(puntaje))
                    
                else:
                    print("*NO CRECE*\nPUNTAJE: %s " % str(puntaje))
                    
            elif controles == "a":
                print("SERPIENTE🐍 ←")
                
                  # SE GENERA COMIDA
                manzana = random.randint(1, 10)

                if manzana == 10:
                    serpiente = serpiente + 1
                    puntaje = puntaje + 100
                    print(" *CRECE*\nPUNTAJE: %s " % str(puntaje))
                    
                else:
                    print("*NO CRECE*\nPUNTAJE: %s " % str(puntaje))
                    
            elif controles == "s":
                print("SERPIENTE🐍 ↓")
                manzana = random.randint(1, 10)

                if manzana == 10:
                    serpiente = serpiente + 1
                    puntaje = puntaje + 100
                    print(" *CRECE*\nPUNTAJE: %s " % str(puntaje))
                    
                else:
                    print("*NO CRECE*\nPUNTAJE: %s " % str(puntaje))
                    
            elif controles == "d":
                print("SERPIENTE🐍 →")
                manzana = random.randint(1, 10)

                if manzana == 10:
                    serpiente = serpiente + 1
                    puntaje = puntaje + 100
                    print(" *CRECE*\nPUNTAJE: %s " % str(puntaje))
                    
                else:
                    print("*NO CRECE*\nPUNTAJE: %s " % str(puntaje))
                    
            else:
                print("Opción Invalida")
            
            controles = (input("Ingrese w, a, s, d, p: "))    
                
        print("Accedio al menu de pausa") 
        
    #OPCION VER REGLAS
        
    elif (opciones == 2):
        
        print(" 1. Mover una serpiente que crece para comer la comida que aparece en la pantalla, no chocar contra los bordes del tablero ni contra la propia cola de la serpiente. Si la serpiente come comida, crece en longitud y se genera una nueva comida en un lugar aleatorio. El juego termina cuando la serpiente choca. ")
    
    else:
        print("Opcion Invalida")
        
    opciones = int(input("Ingrese una opcion:\n1. Jugar\n2. Ver Reglas\n3. Salir\nIngrese una opcion: ")) 
       
    #OPCION SALIR
    
print("Fin del juego")        
        

          
    
           
          
    

















        

