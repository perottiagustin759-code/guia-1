saldo = 1500
opcion = 0
while opcion != 4:
    print("1. Papas Fritas ($500)")
    print("2. Gaseosa ($800)")
    print("3. Ver Saldo")
    print("4. Salir")
    opcion = int(input("Elija una opción: "))
    if opcion == 1:
        if saldo >= 500:
            saldo -= 500
            print("Entrega: Papas Fritas")
        else:
            print("Saldo insuficiente")
    elif opcion == 2:
        if saldo >= 800:
            saldo -= 800
            print("Entrega: Gaseosa")
        else:
            print("Saldo insuficiente")
    elif opcion == 3:
        print("Saldo actual:", saldo)
    elif opcion == 4:
        print("Saliendo") 
    else:
        print("Opción inválida")
if saldo > 0:
    print("Retire su cambio de $", saldo)