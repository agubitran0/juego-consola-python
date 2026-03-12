import random

from classes.Jugador import Jugador
from classes.Enemigo import Enemigo

def main():
    nombreJugador = input("Bienvenido a la aventura. Por favor ingresa tu nombre: ")
    jugador = Jugador(nombreJugador)

    enemigos= [
        Enemigo("Robot", 50, 10),
        Enemigo("Mounstruo", 80, 15),
        Enemigo("Troll", 120, 20)]
    
    enemigosDerrotados = []
    
    print("Comienza tu aventura!")

    while True:
        enemigoActual = random.choice(enemigos)
        if enemigoActual in enemigosDerrotados:
            continue #salta a la siguiente iteracion del while, no ejecuta el codigo debajo
        print(f"Te encuentras con un {enemigoActual.nombre} en tu camino!")

        while enemigoActual.salud > 0:
            accion = input("¿Qué quieres hacer? (atacar/huir): ").lower()
            if accion == "atacar":
                danoJugador = jugador.atacar()
                print(f"Has atacado al {enemigoActual.nombre} y le has causado {danoJugador} de daño.")
                enemigoActual.recibirDano(danoJugador)

                if enemigoActual.salud > 0:
                    danoEnemigo = enemigoActual.atacar()
                    print(f"El {enemigoActual.nombre} te ha atacado y te ha causado {danoEnemigo} de daño.")
                    jugador.recibirDano(danoEnemigo)
                
                #else:
                 #   experienciaGanada = random.randint(20, 50)
                  #  jugador.ganarExperiencia(experienciaGanada)
                   # print(f"Has derrotado al {enemigoActual.nombre} y has ganado {experienciaGanada} de experiencia!")
            elif accion == "huir":
                print("Has decidido huir. El enemigo se aleja.")
                break #salir de la estructura actual (while)

           # else:
            #    print("Acción no válida. Por favor elige 'atacar' o 'huir'.")

        if jugador.salud <= 0:
            print("Has perdido la aventura. Intenta de nuevo.")
            break
        if enemigoActual.salud <= 0:
            enemigosDerrotados.append(enemigoActual)
            enemigos.remove(enemigoActual)

        jugador.ganarExperiencia(20)

        continuar = input("¿Quieres continuar tu aventura? (s/n): ").lower()
        if continuar != "s":
            print("Gracias por jugar. ¡Hasta la próxima!")
            break #sale de los 2 bucles 
        
    if not enemigos:
        print("¡Felicidades! Has derrotado a todos los enemigos y completado la aventura.")

#propio de python -> chequea que si ejec run python en otro lado, ejec solo si coincide con el arch main 
if __name__ == "__main__":    
    main()

        
