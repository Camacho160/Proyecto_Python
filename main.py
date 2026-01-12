"""
OBJETIVO: Desarrollar una aplicación en Python (consola/CLI) que 
permita gestionar usuarios mediante un menú interactivo, aplicando 
fundamentos de programación (variables, condicionales, ciclos y listas),
con el fin de construir una base escalable para futuras versiones y 
prácticas de control de versiones con Git.

"""
CLAVE_CORRECTA = "Ingreso123"
NOMBRE_CORRECTO = "AdmIngre123"

usuario_ingresado = False
intentos = 0

while intentos < 3:
    usuario = input("Ingrese el nombre del usuario: ")
    clave   = input("Ingrese la clave: ")

    if usuario == NOMBRE_CORRECTO and clave == CLAVE_CORRECTA:
        usuario_ingresado = True
        break
    else:
        intentos += 1
        if intentos < 2:
            print("Error, intentalo nuevamente")


if usuario_ingresado:
    print("Bienvenido al sistema...")
else:
    print("Intentos máximos permitidos. Usuario Bloqueado")    
