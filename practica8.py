invitados =[]

while True:
    nombre = input("Ingrese el nombre del invitado (o 'fin' para terminar): ")
    if nombre.lower() == "fin":
        break
    invitados.append(nombre)

    invitados.sort()

    print("\nlista de invitados:")
    for invitado in invitados:
        print(invitado)

        print("\ncantidad total de invitados: ",len(invitados))

    
