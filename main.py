"""
OBJETIVO: Desarrollar una aplicación en Python (consola/CLI) que 
permita gestionar usuarios mediante un menú interactivo, aplicando 
fundamentos de programación (variables, condicionales, ciclos y listas),
con el fin de construir una base escalable para futuras versiones y 
prácticas de control de versiones con Git.

"""
clave_correcta = "Ingreso123"
nombre_correcto = "AdmIngre123"

usuario_ingresado = False
intentos = 0

#Se crea la función antes de utilizarla
def validar_usuario(usuario, clave):
    if usuario == nombre_correcto and clave == clave_correcta:
        return True
    else:
        return False

while intentos < 3:
    usuario = input("Ingrese el nombre del usuario: ")
    clave   = input("Ingrese la clave: ")

#Invoca la funcion
    if validar_usuario(usuario, clave):
        print("Bienvenido al sistema...")
        break
    else:        
        if intentos < 2:                        
            print("Error, intentalo nuevamente")
    intentos += 1
                        


if intentos == 3:
    print("Intentos máximos permitidos. Usuario Bloqueado")    

