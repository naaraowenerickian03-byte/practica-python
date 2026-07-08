salida = "si"
while salida == "si":
  print ("\n... menu ...\n1.sumar\n2.restar\n3.salir.")
  entrada1 = input("seleccione una opcion")
  if entrada1 == "1":
    entrada_suma1 = int(input("ingrese el primer numero a sumar"))
    entrada_suma2 = int(input("ingrese el segundo numero a sumar"))
    resultado = entrada_suma1 + entrada_suma2
    print("el resultado de la suma es: ", resultado)
  elif entrada1 == "2":
    entrada_resta1 = int(input("ingrese el primer numero a restar"))
    entrada_resta2 = int(input("ingrese el segundo numero a restar"))
    resultado = entrada_resta1 - entrada_resta2
    print("el resultado de la resta es: ", resultado)
  elif entrada1 == "3":
    print("programa finalizado")
    salida = "no"
  else:
    print("debes ingresar una opcion valida 1\2\3")