""""Ejercicio de sufrimiento"""

personas = 0
bandera = True
luz = False
aire = False
puerta = False

hora =int(input("Ingrese la hora actual por ejemplo 900 para las 9:00 AM y 1700 para las 5:00 PM: "))
if hora < 0 or hora >= 2400:
    print("Hora no válida. Por favor ingrese una hora entre 0000 y 2359.")
else:
    while bandera is True:
        if hora >= 900 and hora < 1700:
            puerta = True
            print(f"Hora: {hora}, Personas: {personas}, Luz: {luz}, Aire: {aire}, Puerta: {puerta}")
            accion = input("Ingrese 'entrar' para que una persona entre, 'salir' para que una persona salga, o 'finalizar jornada' para terminar: ")
            if accion == 'entrar':
                personas += 1
                luz = True
                aire = True
            elif accion == 'salir':
                if personas > 0:
                    personas -= 1
                    if personas == 0:
                        luz = False
                        aire = False
            elif accion == 'finalizar jornada':
                bandera = False
                print("Jornada finalizada.")
            else:
                print("Acción no válida. Intente de nuevo.")
        else:
            puerta = False
            print("ingrese una hora entre 900 y 1700 para que la puerta esté abierta.")
            bandera = False
