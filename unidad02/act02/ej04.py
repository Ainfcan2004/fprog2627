# Este script solicita al usuario un número de puerto y comprueba si se encuentra dentro del rango
# válido (0-65535). Según el número introducido, clasifica el puerto en tres categorías:
# bien conocido (0-1023), registrado (1024-49151) o dinámico (49152-65535).
# Si el puerto pertenece al rango de puertos bien conocidos, utiliza una estructura match-case
# para identificar algunos servicios asociados a puertos concretos, como FTP (21), SSH (22),
# DNS (53), HTTP (80) y HTTPS (443). Si no coincide con ninguno, indica que se trata de otro servicio.
# Finalmente, muestra un mensaje de error si el número de puerto está fuera del rango permitido.
PUERTO_MIN = 0
PUERTO_MAX = 65535
LIMITE_BIEN_CONOCIDO = 1023
LIMITE_REGISTRADO = 49151

puerto = int(input("Número de puerto: "))

if puerto < PUERTO_MIN:
    print("Puerto no válido")
elif puerto > PUERTO_MAX:
    print("Puerto no válido")
elif puerto <= LIMITE_BIEN_CONOCIDO:
    print("Puerto bien conocido")

    match puerto:
        case 21:
            print("Servicio: FTP")
        case 22:
            print("Servicio: SSH")
        case 53:
            print("Servicio: DNS")
        case 80:
            print("Servicio: HTTP")
        case 443:
            print("Servicio: HTTPS")
        case _:
            print("Servicio: otro")

elif puerto <= LIMITE_REGISTRADO:
    print("Puerto registrado")
else:
    print("Puerto dinámico")