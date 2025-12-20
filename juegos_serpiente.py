
# JUEGO DE LA SERPIENTE

import random



def mostrar_menu():
    print("\nOpciones:")
    print("1. Jugar")
    print("2. Ver reglas")
    print("3. Salir")
    return int(input("Ingrese una opcion: "))


def ver_reglas():
    print("\nREGLAS DEL JUEGO:")
    print("1. Mueve la serpiente usando w, a, s, d.")
    print("2. Si la serpiente come comida, crece y aumenta el puntaje.")
    print("3. Presiona 'p' para pausar el juego.")


def generar_comida():
    return random.randint(1, 10)


def mover_serpiente(direccion):
    direcciones = {
        "w": "↑",
        "a": "←",
        "s": "↓",
        "d": "→"
    }
    print(f"SERPIENTE 🐍 {direcciones[direccion]}")


def jugar():
    serpiente = ["🟩"]  
    puntaje = 0
    tecla_pausa = "p"
    controles_validos = ["w", "a", "s", "d", "p"]

    print("\nJuego iniciado")
    control = input("Ingrese w, a, s, d, p: ")

    while control != tecla_pausa:

        if control in controles_validos:

            if control != "p":
                mover_serpiente(control)
                comida = generar_comida()

                if comida == 10:
                    serpiente.append("🟩")
                    puntaje += 100
                    print("*CRECE*")
                else:
                    print("*NO CRECE*")

                print("PUNTAJE:", puntaje)
                print("TAMAÑO SERPIENTE:", len(serpiente))

        else:
            print("Opcion invalida")

        control = input("Ingrese w, a, s, d, p: ")

    print("\nJuego en pausa. Volviendo al menu...")




opcion = mostrar_menu()

while opcion != 3:

    if opcion == 1:
        jugar()

    elif opcion == 2:
        ver_reglas()

    else:
        print("Opcion invalida")

    opcion = mostrar_menu()

print("Fin del juego")

        

          
    
           
          
    

















        

