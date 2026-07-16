usu_correcto = "admin"
contra_correcta ="1234"
int_mini = 0
int_max = 3

while int_mini <int_max:
    usuario_ingresado = input("ingrese usuario: ")
    contraseña_ingresada = input("ingrese contraseña: ")
    if usuario_ingresado == usu_correcto and contraseña_ingresada == contra_correcta:
        print(" inicio de sesion correcto")
        break
    else:
       print("usuario o contraseña incorrecta")
       int_mini +=1
       if int_mini == int_max:
           print("usuario bloqueado")
           

      


    
