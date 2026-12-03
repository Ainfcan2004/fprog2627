# Este script comprueba si una nueva contraseña cumple una serie de requisitos de seguridad.
# Solicita al usuario su nombre de usuario y la contraseña que desea establecer. Después,
# verifica que la contraseña tenga al menos 8 caracteres, que no contenga espacios, que no
# esté formada únicamente por números o letras y que incluya al menos una letra mayúscula.
# También comprueba que la contraseña no contenga el nombre de usuario.
# Si alguna condición no se cumple, muestra el mensaje de error correspondiente.
# Si todas las comprobaciones son correctas, indica que la contraseña es válida y clasifica
# su nivel de seguridad: fuerte si tiene 12 caracteres o más, y aceptable si tiene menos.
LONGITUD_MINIMA = 8
LONGITUD_FUERTE = 12

usuario = input("Usuario: ").strip()
contrasena = input("Nueva contraseña: ")

if len(contrasena) < LONGITUD_MINIMA:
    print(f"Error: debe tener al menos {LONGITUD_MINIMA} caracteres")
elif " " in contrasena:
    print(f"Error: no puede contener espacios")
elif contrasena.isdigit():
    print(f"Error: no puede estar formada solo por números")
elif contrasena.isalpha():
    print(f"Error: no puede estar formada solo por letras")
elif not any(letra.isupper() for letra in contrasena):
    print(f"Error: debe tener al menos una letra mayúscula")
elif usuario.lower() in contrasena.lower():
    print(f"Error: no puede contener el nombre de usuario")
else:
    print(f"Contraseña válida")

    if len(contrasena) >= LONGITUD_FUERTE:
        print(f"Nivel: fuerte")
    else:
        print(f"Nivel: aceptable")