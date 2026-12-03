# Este script realiza una comprobación básica de acceso mediante un nombre de usuario y una
# contraseña establecidos previamente. Solicita al usuario sus credenciales y normaliza el nombre
# de usuario eliminando los espacios al principio y al final y convirtiéndolo a minúsculas.
# Después, compara el usuario y la contraseña introducidos con los valores correctos.
# Si ambos coinciden, muestra un mensaje indicando que el acceso ha sido concedido.
# Si alguno de los datos es incorrecto, muestra un mensaje informando de que las credenciales
# no son válidas.
USUARIO_CORRECTO = "admin"
CONTRASENA_CORRECTA = "Fprog2627"

usuario = input("Usuario: ").strip().lower()
contrasena = input("Contraseña: ")

if usuario == USUARIO_CORRECTO and contrasena == CONTRASENA_CORRECTA:
    print(f"Acceso concedido")
else:
    print(f"Usuario o contraseña incorrectos")