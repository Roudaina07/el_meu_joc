import __init__
import personatges
import combat
import pamtalla
def main():
    jugador1= personatges.crear_jugador("Roudaina")
    jugador2=personatges.crear_jugador("Angela")
    pantalla.mostrar(jugador1)
    pantalla.mostrar(jugador2)
    pantalla.iniciar_combate()
    while jugador1["vida"]>0 and jugador2["vida"]>0:
        combat.atacar(jugador1,jugador2)
        if jugador2["vida"]>0:
            combat.atacar(jugador2,jugador1)
        pantalla.mostrar(jugador1)
        pantalla.mostrar(jugador2)
    if jugador1["vida"]>0:
        pantalla.ganador1()
    if jugador2["vida"]>0:
        pantalla.ganador2()
    pantalla.fin_combat()

if __name__ ==  "__main__":
    main()